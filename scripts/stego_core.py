#!/usr/bin/env python3
# stego_core.py - CTF 隐写公共核心: 提取 / 二次解码 / 检测
# 设计目标(2026-09-24 覆盖增强):
#   - 图像: RGB / RGBA(含 alpha) / P(调色板索引 + palette 字节) 全部支持
#   - 通道序: rgb / bgr
#   - 遍历: 行优先 / 列优先
#   - 比特平面: bit 0..7
#   - 比特序: lsb / msb
#   - 抽样: 每 step 个像素取一个 (CTF 常见降采样)
#   - 二次解码: base64 / hex / gzip / zlib / rot13 (仅对头部尝试, 防全流解码卡死)
import re
import base64
import zlib

# flag 形态无关检测(2026-09-24 再次增强):
#   1) word{...}               任意字母数字前缀 + 花括号 -> flag{...} / 0xGame{...} / ctf{...} / NSSCTF{...}
#   2) keyword(...) [...] <...> 仅关键词用圆/方/尖括号   -> flag(...) / key[...] / secret<...>
#   3) keyword [:=-](->) value 分隔符式(支持 flag: / ctf= / key->) -> flag: xxx / ctf=yyy
#   关键词: flag/ctf/key/secret/token/answer/pass/pwd/code (忽略大小写)
_KEYWORDS = rb"(?:flag|ctf|key|secret|token|answer|pass|pwd|code)"
_WORD = rb"[A-Za-z0-9_]{2,24}"
_BRACES = (
    rb"\{[ -~]{1,300}\}"
    rb"|\([ -~]{1,300}\)"
    rb"|\[[ -~]{1,300}\]"
    rb"|<[ -~]{1,300}>"
)
_TOKEN = rb"[A-Za-z0-9_+/=]{4,160}"
FLAG_RE = re.compile(
    rb"(?:" + _KEYWORDS + rb"|" + _WORD + rb")\{[ -~]{1,300}\}"
    rb"|" + _KEYWORDS + rb"(?:\(\s*[ -~]{1,300}\)|\[\s*[ -~]{1,300}\]|<\s*[ -~]{1,300}>)"
    rb"|" + _KEYWORDS + rb"(?:[:=\-]>\s*|[:=\-]\s*)(?:" + _BRACES + rb"|" + _TOKEN + rb")",
    re.IGNORECASE,
)

# 头部可读片段里"疑似 flag"的判定(配合 detect 的 head 分支, 覆盖无花括号形态)
HEAD_BR = re.compile(r"[{}()\[\]<]")
HEAD_KWSEP = re.compile(r"(?:flag|ctf|key|secret|token|answer|pass|pwd|code)\s*[:=\-]", re.IGNORECASE)


def head_ascii(data, maxlen=200):
    out = []
    for c in data:
        if 32 <= c < 127 or c in (9, 10, 13):
            out.append(chr(c))
        else:
            break
        if len(out) >= maxlen:
            break
    return "".join(out)


def plane_bits(img, bit, chs, traverse="row"):
    """返回该 bit 平面的位序列(list[int])。

    - P 模式: chs 忽略, 返回像素索引序列的对应位 (每行/列优先)
    - 其它: 按 chs 通道顺序, 逐像素取位
    """
    if img.mode == "P":
        idx_bytes = img.tobytes()  # P 模式 tobytes 即索引序列
        if traverse == "col":
            # 列优先重排索引
            W, H = img.size
            idx_bytes = bytes(idx_bytes[y * W + x] for y in range(H) for x in range(W))
        return [(b >> bit) & 1 for b in idx_bytes]

    px = list(img.getdata())
    if traverse == "col":
        W, H = img.size
        pts = [(x, y) for y in range(H) for x in range(W)]
        get = lambda i: px[i[1] * W + i[0]]
    else:
        pts = range(len(px))
        get = lambda i: px[i]
    bits = []
    for i in pts:
        p = get(i)
        for c in chs:
            bits.append((p[c] >> bit) & 1)
    return bits


def sample_step(bits, nch, step):
    if step <= 1 or nch <= 1:
        return bits
    out = []
    for i in range(0, len(bits), nch):
        if (i // nch) % step == 0:
            out.extend(bits[i:i + nch])
    return out


def bits_to_bytes(bits, byteorder="lsb"):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for j in range(8):
            b = bits[i + j]
            if byteorder == "msb":
                byte = (byte << 1) | b
            else:
                byte |= b << j
        out.append(byte)
    return bytes(out)


def try_decode(data, maxlen=4096):
    """对数据头部尝试常见二次编码, 返回 [(name, decoded_bytes)]。"""
    results = []
    head = data[:maxlen]
    # base64
    try:
        s = head.decode("latin1")
        m = re.search(r"[A-Za-z0-9+/]{8,}={0,2}", s)
        if m:
            cand = m.group(0)
            pad = (-len(cand)) % 4
            dec = base64.b64decode(cand + "=" * pad, validate=False)
            if dec and (dec[:1].isalpha() or b"{" in dec or len(dec) > 4):
                results.append(("base64", dec))
    except Exception:
        pass
    # hex
    try:
        s = head.decode("latin1")
        m = re.search(r"(?:[0-9a-fA-F]{2}){4,}", s)
        if m:
            h = m.group(0)
            if len(h) % 2 == 0:
                dec = bytes.fromhex(h)
                if dec:
                    results.append(("hex", dec))
    except Exception:
        pass
    # gzip / zlib
    for name, func in (("gzip", lambda d: zlib.decompress(d, 16 + zlib.MAX_WBITS)),
                       ("zlib", lambda d: zlib.decompress(d))):
        try:
            dec = func(head)
            if dec:
                results.append((name, dec))
        except Exception:
            pass
    # 注: 不试 rot13 —— 任意 ASCII 经 rot13 都会"看起来像 flag", 误报极高且几乎非出题本意
    return results


def detect(data):
    """返回 list of (label, text_bytes)。"""
    hits = []
    m = FLAG_RE.search(data)
    if m:
        hits.append(("regex", m.group(0)))
    hs = head_ascii(data)
    if len(hs.strip()) >= 8 and (HEAD_BR.search(hs) or HEAD_KWSEP.search(hs)):
        hits.append(("head", hs[:120].encode("latin1")))
    for name, dec in try_decode(data):
        dm = FLAG_RE.search(dec)
        if dm:
            hits.append((f"decode:{name}", dm.group(0)))
        dh = head_ascii(dec)
        if len(dh.strip()) >= 8 and (HEAD_BR.search(dh) or HEAD_KWSEP.search(dh)):
            hits.append((f"decode:{name}:head", dh[:120].encode("latin1")))
    # 整段可读文本
    try:
        s = data.decode("utf-8")
        if s.strip():
            printable = sum(1 for ch in s if ch.isprintable() or ch in "\n\r\t")
            if printable / len(s) > 0.9 and len(s) > 8:
                hits.append(("text", s[:200].encode("utf-8")))
    except Exception:
        pass
    return hits


def scan_image(img, deep=False):
    """综合扫描一张图, 返回 [(ctx, label, text_bytes)]。"""
    hits = []
    bits = list(range(8)) if deep else [0, 1]
    steps = [1, 3, 7] if deep else [1]
    mode = img.mode
    if mode == "P":
        ch_plans = [None]
    elif mode == "RGBA":
        # 含单通道/三通道/四通道交织, 覆盖"仅 alpha 藏数据"的题型
        ch_plans = [[0], [1], [2], [3], [0, 1, 2, 3], [2, 1, 0, 3]]
    elif mode == "LA":
        ch_plans = [[0], [1], [0, 1]]
    elif mode == "RGB":
        ch_plans = [[0], [1], [2], [0, 1, 2], [2, 1, 0]]
    else:
        img = img.convert("RGB")
        ch_plans = [[0], [1], [2], [0, 1, 2], [2, 1, 0]]

    for chs in ch_plans:
        nch = len(chs) if chs else 1
        for bit in bits:
            for traverse in ("row", "col"):
                if mode == "P":
                    base = plane_bits(img, bit, None, traverse)
                else:
                    base = plane_bits(img, bit, chs, traverse)
                for step in steps:
                    b = base if step == 1 else sample_step(base, nch, step)
                    for byteorder in ("lsb", "msb"):
                        data = bits_to_bytes(b, byteorder)
                        for label, text in detect(data):
                            ctx = f"chs={chs} bit={bit} {traverse} step={step} {byteorder}"
                            hits.append((ctx, label, bytes(text)))
    # P 模式额外扫 palette 字节序列
    if mode == "P":
        pal = img.getpalette() or []
        pseq = bytes(pal)
        for bit in bits:
            bp = [(x >> bit) & 1 for x in pseq]
            for byteorder in ("lsb", "msb"):
                data = bits_to_bytes(bp, byteorder)
                for label, text in detect(data):
                    hits.append((f"palette bit={bit} {byteorder}", label, bytes(text)))
    return hits
