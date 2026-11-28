#!/usr/bin/env python3
# misc_auto.py - CTF Misc 通用脚本化解法(无需外部工具)
#   1) 编码/古典密码自动链: base 系列 / hex / rot13/47 / 凯撒爆破 / atbash
#                          / 摩尔斯 / 栅栏 / URL / 反转, 支持多层递归
#   2) 零宽字符隐写 (zero-width stego)
#   3) PNG IHDR 宽高 CRC 爆破 (宽高被改小的题, 还原被裁掉的半张图)
#   4) GIF 分帧 (逐帧导出 + 帧延时分析 + 每帧 LSB 复扫)
#   5) 双图 XOR 差分 (盲水印/双图题)
#   6) ZIP 伪加密检测与修复
import argparse
import base64
import codecs
import os
import re
import struct
import sys
import zlib
from collections import Counter
from urllib.parse import unquote

from PIL import Image

import stego_core as sc

MAX_DEPTH = 3
HEAD = 8192

# ---------------- 1) 编码 / 古典密码链 ----------------
B64_RE = re.compile(rb"[A-Za-z0-9+/]{8,}={0,2}")
B32_RE = re.compile(rb"[A-Z2-7]{8,}={0,6}")
HEX_RE = re.compile(rb"(?:[0-9a-fA-F]{2}){4,}")

MORSE_TAB = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
    "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
    "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z", "-----": "0", ".----": "1", "..---": "2",
    "...--": "3", "....-": "4", ".....": "5", "-....": "6", "--...": "7",
    "---..": "8", "----.": "9", "-.-.--": "!", ".-.-.-": ".", "--..--": ",",
    "..--..": "?", "-....-": "-", "-..-.": "/", ".--.-.": "@", "---...": ":",
}


def _try(fn, *a):
    try:
        return fn(*a)
    except Exception:
        return None


def base_variants(data):
    """base 系列 + hex, 返回 [(name, decoded_bytes)]。"""
    out = []
    specs = (
        ("base64", B64_RE, lambda b: base64.b64decode(b + b"=" * ((-len(b)) % 4))),
        ("base32", B32_RE, lambda b: base64.b32decode(b + b"=" * ((-len(b)) % 8))),
        ("base16", HEX_RE, lambda b: base64.b16decode(b, casefold=True)),
    )
    for name, rx, fn in specs:
        for m in list(rx.finditer(data[:HEAD]))[:5]:
            d = _try(fn, m.group(0))
            if d and len(d) >= 2:
                out.append((name, d))
    for name, fn in (("base85", base64.b85decode), ("ascii85", base64.a85decode)):
        d = _try(fn, data[:HEAD].strip())
        if d and len(d) >= 2:
            out.append((name, d))
    for m in list(HEX_RE.finditer(data[:HEAD]))[:5]:
        h = m.group(0)
        if len(h) % 2 == 0:
            d = _try(bytes.fromhex, h.decode("latin1"))
            if d:
                out.append(("hex", d))
    return out


def _rot(s, n):
    o = []
    for c in s:
        if "a" <= c <= "z":
            o.append(chr((ord(c) - 97 + n) % 26 + 97))
        elif "A" <= c <= "Z":
            o.append(chr((ord(c) - 65 + n) % 26 + 65))
        else:
            o.append(c)
    return "".join(o)


def _rot47(s):
    return "".join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c
                   for c in s)


def _atbash(s):
    o = []
    for c in s:
        if "a" <= c <= "z":
            o.append(chr(219 - ord(c)))
        elif "A" <= c <= "Z":
            o.append(chr(155 - ord(c)))
        else:
            o.append(c)
    return "".join(o)


def _enc(s):
    """安全编码: latin1 存不下(如 URL 解出中文)时退回 utf-8, 保证下游按字节处理不崩。"""
    try:
        return s.encode("latin1")
    except UnicodeEncodeError:
        return s.encode("utf-8", "replace")


def _morse(text):
    if not text or not re.fullmatch(r"[.\-/\s]+", text.strip()):
        return None
    out = []
    for word in text.strip().split("/"):
        for tok in word.split():
            out.append(MORSE_TAB.get(tok, "?"))
        out.append(" ")
    return "".join(out).strip()


def _railfence_decrypt(s, rails):
    if rails < 2 or rails >= len(s):
        return None
    pat = list(range(rails)) + list(range(rails - 2, 0, -1))
    idx = [pat[i % len(pat)] for i in range(len(s))]
    out = [""] * len(s)
    p = 0
    for r in range(rails):
        for i, v in enumerate(idx):
            if v == r:
                out[i] = s[p]
                p += 1
    return "".join(out)


def text_variants(data):
    """rot / 凯撒爆破 / atbash / 摩尔斯 / 栅栏 / URL / 反转。"""
    out = []
    try:
        s = data.decode("latin1")
    except Exception:
        return out
    if not s.strip():
        return out
    # 只处理像文本的数据
    printable = sum(1 for c in s[:HEAD] if 32 <= ord(c) < 127 or c in "\r\n\t")
    if printable / max(1, len(s[:HEAD])) < 0.6:
        return out

    cand = [("rot13", _try(lambda: codecs.encode(s, "rot13"))),
            ("rot47", _rot47(s)),
            ("atbash", _atbash(s))]
    for name, v in cand:
        if v and v != s:
            out.append((name, _enc(v)))
    # 凯撒全偏移爆破
    for n in range(1, 26):
        v = _rot(s, n)
        if v != s:
            out.append((f"caesar+{n}", _enc(v)))
    # 摩尔斯
    v = _morse(s)
    if v and v != s:
        out.append(("morse", _enc(v)))
    # 栅栏 2..10
    for r in range(2, 11):
        v = _railfence_decrypt(s.replace("\n", "").replace(" ", ""), r)
        if v and v != s:
            out.append((f"railfence{r}", _enc(v)))
    # URL
    if "%" in s:
        v = _try(unquote, s)
        if v and v != s:
            out.append(("url", _enc(v)))
    # 反转
    out.append(("reverse", data[::-1]))
    return out


def _transforms(data):
    return base_variants(data) + text_variants(data)


def codec_chain(data, maxdepth=MAX_DEPTH, budget=1500):
    """递归变换搜索 flag, 返回 [(路径, flag_bytes)]。

    关键: 命中后**不能 return** —— 中间层命中往往是"半成品"
    (例: base64 解出的是 rot13 后的 flag, 形如 synt{...}, 也会被通用
    word{...} 命中)。提前收手就再也走不到下一层的真 flag。
    改为记录后继续往下走, 用 budget 控制组合爆炸。
    """
    found = []
    seen = set()
    nodes = [0]

    def walk(d, path, depth):
        if depth > maxdepth or nodes[0] > budget:
            return
        nodes[0] += 1
        key = (d[:96], tuple(path))
        if key in seen:
            return
        seen.add(key)
        m = sc.FLAG_RE.search(d)
        if m:
            # path 为空 = 原始文件里就是明文 flag, 这本身就是结果, 必须报
            found.append((" -> ".join(path) or "明文", m.group(0)))
        for name, nd in _transforms(d):
            if not nd or nd == d:
                continue
            walk(nd, path + [name], depth + 1)

    walk(data, [], 0)
    return found


# ---------------- 2) 零宽字符隐写 ----------------
ZW_SET = set(range(0x200B, 0x2010)) | {0x2060, 0xFEFF} | set(range(0x202A, 0x202F)) \
    | set(range(0x2061, 0x2065))


def zero_width(text):
    """从文本中抽出零宽字符序列并按 0/1 还原字节。

    关键: 0/1 的归属要按**首次出现顺序**定, 不能按出现频率 ——
    1 比 0 多时按频率取会把整串位翻转, 解出纯乱码。
    两种极性都试, 优先返回能命中 FLAG_RE 的那个。
    """
    zw = [c for c in text if ord(c) in ZW_SET]
    if len(zw) < 8:
        return None
    order = []
    for c in zw:
        if c not in order:
            order.append(c)
    if len(order) < 2:
        return None
    cands = []
    for mapping in ({order[0]: 0, order[1]: 1}, {order[0]: 1, order[1]: 0}):
        bits = [mapping[c] for c in zw if c in mapping]
        if len(bits) >= 8:
            cands.append(sc.bits_to_bytes(bits, "msb"))
    for d in cands:
        if sc.FLAG_RE.search(d):
            return d
    return cands[0] if cands else None


# ---------------- 3) PNG 宽高 CRC 爆破 ----------------
def png_size_bruteforce(data):
    """爆破 IHDR 中被篡改的宽/高, 返回 [(axis, value)]。"""
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return []
    w, h = struct.unpack(">II", data[16:24])
    rest = data[24:29]
    crc = struct.unpack(">I", data[29:33])[0]
    declared = {"width": w, "height": h}
    hits = []
    for axis, fixed in (("width", h), ("height", w)):
        for v in range(1, 65536):
            # 与声明值一致 = 根本没被篡改, 正常 PNG 都会走到这里, 必须跳过
            # (否则每张正常图都会被误报"宽高被篡改")
            if v == declared[axis]:
                continue
            if axis == "width":
                cand = struct.pack(">II", v, fixed) + rest
            else:
                cand = struct.pack(">II", fixed, v) + rest
            if zlib.crc32(b"IHDR" + cand) & 0xFFFFFFFF == crc:
                hits.append((axis, v, fixed))
                break
    return hits


def fix_png_size(data, axis, value, fixed):
    if axis == "width":
        nd = struct.pack(">II", value, fixed) + data[24:29]
    else:
        nd = struct.pack(">II", fixed, value) + data[24:29]
    crc = zlib.crc32(b"IHDR" + nd) & 0xFFFFFFFF
    return data[:16] + nd + struct.pack(">I", crc) + data[33:]


# ---------------- 4) GIF 分帧 ----------------
def gif_frames(path, outdir, maxframes=30):
    im = Image.open(path)
    os.makedirs(outdir, exist_ok=True)
    info = []
    i = 0
    while i < maxframes:
        try:
            im.seek(i)
        except EOFError:
            break
        dur = im.info.get("duration")
        frame = im.convert("RGB")
        fp = os.path.join(outdir, f"frame_{i:03d}.png")
        frame.save(fp)
        flags = []
        with open(fp, "rb") as fh:
            raw = fh.read()
        m = sc.FLAG_RE.search(raw)
        if m:
            flags.append(("raw", m.group(0)))
        for ctx, label, text in sc.scan_image(frame, deep=False):
            flags.append((f"lsb:{ctx}", bytes(text)))
            break
        info.append((i, dur, fp, flags))
        i += 1
    return info


# ---------------- 5) 双图 XOR ----------------
def xor_images(a, b, out):
    ia = Image.open(a).convert("RGB")
    ib = Image.open(b).convert("RGB")
    if ia.size != ib.size:
        return None, "两张图尺寸不一致"
    pa = list(ia.getdata())
    pb = list(ib.getdata())
    o = Image.new("RGB", ia.size)
    o.putdata([(x[0] ^ y[0], x[1] ^ y[1], x[2] ^ y[2]) for x, y in zip(pa, pb)])
    o.save(out)
    raw = open(out, "rb").read()
    m = sc.FLAG_RE.search(raw)
    return out, (m.group(0) if m else None)


# ---------------- 6) ZIP 伪加密 ----------------
def zip_fake_encrypt(path, out=None):
    """检测并修复 ZIP 伪加密(通用标志位 bit0 被置 1 但数据未真正加密)。"""
    with open(path, "rb") as fh:
        data = bytearray(fh.read())
    if data[:2] != b"PK":
        return None
    fixed = 0
    # 本地文件头: PK\x03\x04, 标志位在偏移 6-8
    i = 0
    while True:
        i = data.find(b"PK\x03\x04", i)
        if i == -1:
            break
        if struct.unpack("<H", data[i + 6:i + 8])[0] & 1:
            data[i + 6] &= 0xFE
            fixed += 1
        i += 4
    # 中央目录: PK\x01\x02, 标志位在偏移 8-10
    i = 0
    while True:
        i = data.find(b"PK\x01\x02", i)
        if i == -1:
            break
        if struct.unpack("<H", data[i + 8:i + 10])[0] & 1:
            data[i + 8] &= 0xFE
            fixed += 1
        i += 4
    if not fixed:
        return 0
    if out:
        with open(out, "wb") as fh:
            fh.write(bytes(data))
    return fixed


# ---------------- 主流程 ----------------
def main():
    ap = argparse.ArgumentParser(description="CTF Misc 通用脚本化解法")
    ap.add_argument("file")
    ap.add_argument("--xor", help="第二张图, 做双图 XOR 差分")
    ap.add_argument("--outdir", help="GIF 分帧 / 修复文件输出目录")
    args = ap.parse_args()

    # 产物一律落在脚本目录, 不污染源文件所在目录(如 Desktop)
    here = os.path.dirname(os.path.abspath(__file__))
    safe = os.path.basename(args.file)

    if args.xor:
        out = args.outdir or os.path.join(here, safe + ".xor.png")
        p, extra = xor_images(args.file, args.xor, out)
        if p is None:
            print(f"[!] {extra}")
            return 1
        print(f"[+] XOR 差分图 -> {p}")
        print(f"[{'✓' if extra else 'x'}] " + (f"flag: {extra!r}" if extra else "差分图未直接含 flag, 请目视"))
        return 0 if extra else 1

    with open(args.file, "rb") as fh:
        data = fh.read()
    print(f"[*] {args.file}: {len(data)} 字节")
    hit = False

    # 1) 编码链
    print("\n--- 编码/古典密码链 ---")
    for path, flag in codec_chain(data):
        print(f"[HIT] {path}: {bytes(flag)!r}")
        hit = True
    if not hit:
        print("[*] 编码链未命中。")

    # 2) 零宽字符
    print("\n--- 零宽字符隐写 ---")
    try:
        text = data.decode("utf-8", "replace")
    except Exception:
        text = ""
    zw = zero_width(text)
    if zw:
        m = sc.FLAG_RE.search(zw)
        print(f"[HIT] 零宽还原: {zw[:120]!r}" + (f"  <== FLAG: {m.group(0)!r}" if m else ""))
        hit = hit or bool(m)
    else:
        print("[*] 未发现零宽字符序列。")

    # 3) PNG 宽高爆破
    if data[:4] == b"\x89PNG":
        print("\n--- PNG IHDR 宽高 CRC 爆破 ---")
        hs = png_size_bruteforce(data)
        if hs:
            for axis, v, fixed in hs:
                print(f"[HIT] {axis} 被篡改: 声明值不正确, 真实值 = {v} (另一维 {fixed})")
                if args.outdir:
                    os.makedirs(args.outdir, exist_ok=True)
                    op = os.path.join(args.outdir, os.path.basename(args.file) + f".fix_{axis}.png")
                    with open(op, "wb") as fh:
                        fh.write(fix_png_size(data, axis, v, fixed))
                    print(f"      [+] 已修复 -> {op}")
            hit = True
        else:
            print("[*] 宽高与 CRC 一致, 未被篡改。")

    # 4) GIF 分帧
    if data[:3] == b"GIF":
        print("\n--- GIF 分帧 ---")
        outdir = args.outdir or os.path.join(here, safe + "_frames")
        info = gif_frames(args.file, outdir)
        durs = []
        for i, dur, fp, flags in info:
            durs.append(dur)
            tag = ""
            if flags:
                tag = "  <== " + repr(flags[0][1][:80])
                hit = True
            print(f"    frame {i}: duration={dur} -> {fp}{tag}")
        if len(set(d for d in durs if d)) > 1:
            print(f"[*] 帧延时不一致: {durs}  (延时本身可能编码信息)")

    # 5) ZIP 伪加密
    if data[:2] == b"PK":
        print("\n--- ZIP 伪加密 ---")
        n = zip_fake_encrypt(args.file, os.path.join(here, safe + ".fix.zip"))
        if n:
            print(f"[HIT] 检测到并修复 {n} 处加密标志位")
            hit = True
        else:
            print("[*] 未发现伪加密标志。")

    print("\n" + "=" * 50)
    print("MISC SUMMARY: " + ("发现线索, 见上" if hit else "未发现 flag"))
    return 0 if hit else 1


if __name__ == "__main__":
    sys.exit(main())
