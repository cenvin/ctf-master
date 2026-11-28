#!/usr/bin/env python3
# zip_real_crack.py - 真加密 ZIP (ZipCrypto) 已知明文攻击 (bkcrack)
#
# 适用场景: ZIP 内文件被 ZipCrypto **真加密**(不是伪加密), 且我们掌握该文件的部分
#   明文内容。CTF 里最常见的情形: 压缩包里是一张 PNG, 而 PNG 文件头是公开常量。
#
# 与 misc_auto 的 ZIP 伪加密修复的区别:
#   - 伪加密: 数据其实没加密, 只是标志位 bit0 被置 1 -> 清掉标志位即可 (misc_auto 处理)
#   - 真加密: 数据确实被 ZipCrypto 加密 -> 必须拿到内部密钥才能解密, 本题走明文攻击
#
# 流程:
#   1) 解析 ZIP 本地文件头, 找出被加密的条目, 区分真/伪加密
#   2) 对真加密且已知明文的条目跑 bkcrack 已知明文攻击, 拿内部密钥(3 个 32-bit)
#   3) 用密钥解密(并解压)该条目
#   4) 对解密结果做 PLTE LSB / 整文件 detect 找 flag
#
# 用法:
#   python zip_real_crack.py <zip>
#   python zip_real_crack.py <zip> --entry flag.png
#   python zip_real_crack.py <zip> --plaintext 0 89504e470d0a1a0a0000000d49484452
#
# 依赖: bkcrack 可执行文件, 通过以下顺序定位
#   1) 环境变量 BKRACK
#   2) ../zipanalyze/tools/bkcrack-1.7.0-win64/bkcrack.exe  (本机工作台的部署位置)
#   3) <脚本目录>/tools/bkcrack-1.7.0-win64/bkcrack.exe
import argparse
import os
import re
import struct
import subprocess
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))

# PNG 文件头前 16 字节是公开常量, 适合做已知明文 (offset 0)
PNG_HEAD = "89504e470d0a1a0a0000000d49484452"

# 按扩展名给出"已知明文" (offset, hex)。目前只自动支持 PNG (16 字节足够 bkcrack)。
# GIF89a 仅 6 字节 / JPG 无连续 12 字节已知明文 -> 暂不支持自动, 需要用户用 --plaintext 指定。
KNOWN = {".png": ("0", PNG_HEAD)}

# 常见文件 magic, 用于判断"被置加密标志但数据仍是明文"的伪加密
MAGICS = (
    b"\x89PNG", b"\xff\xd8\xff", b"GIF", b"PK", b"%PDF", b"BM",
    b"\x7fELF", b"ID3", b"OggS", b"RIFF",
)


def find_bkcrack():
    cand = []
    if os.environ.get("BKRACK"):
        cand.append(os.environ["BKRACK"])
    cand.append(os.path.join(HERE, "..", "zipanalyze", "tools",
                             "bkcrack-1.7.0-win64", "bkcrack.exe"))
    cand.append(os.path.join(HERE, "tools", "bkcrack-1.7.0-win64", "bkcrack.exe"))
    for c in cand:
        if c and os.path.exists(c):
            return os.path.abspath(c)
    return None


def iter_local_entries(data):
    """逐条解析本地文件头, yield dict。"""
    i = 0
    n = len(data)
    while True:
        i = data.find(b"PK\x03\x04", i)
        if i == -1:
            break
        if i + 30 > n:
            break
        (flag, method, _time, _date, _crc, csize, usize, namelen,
         extralen) = struct.unpack("<HHHHIIIHH", data[i + 6:i + 30])
        name = data[i + 30:i + 30 + namelen]
        try:
            name_s = name.decode("utf-8", "replace")
        except Exception:
            name_s = repr(name)
        data_start = i + 30 + namelen + extralen
        yield dict(off=i, flag=flag, method=method, csize=csize,
                   usize=usize, name=name_s, data_start=data_start)
        # 跳到下一条: 以 csize 前进; 防止 csize=0 时死循环
        i = data_start + csize if csize else i + 4


def parse_central(data):
    """解析中央目录, 返回 {entry_name: general_purpose_flag}。"""
    res = {}
    i = data.find(b"PK\x01\x02")
    n = len(data)
    while i != -1:
        if i + 46 > n:
            break
        flag, = struct.unpack("<H", data[i + 8:i + 10])
        namelen, = struct.unpack("<H", data[i + 28:i + 30])
        name = data[i + 46:i + 46 + namelen]
        try:
            name_s = name.decode("utf-8", "replace")
        except Exception:
            name_s = repr(name)
        res[name_s] = flag
        i = data.find(b"PK\x01\x02", i + 4)
    return res


def classify(entries, data, central):
    """区分真/伪/未加密。返回 list of dict(status, entry, head)。

    真加密的判定不能只看本地头的 bit0: CTF 里常见坑是
      本地头 bit0=0, 但中央目录 bit0=1, 且实际上数据被 ZipCrypto 加密
      (标志位被篡改/标错)。可靠判据: 加密 = 本地bit0 | 中央bit0
      | (method=0 且 csize == usize+12, 多出的 12 字节是 ZipCrypto 加密头)。
    伪加密: 标志位被置 1, 但数据仍是明文(以已知 magic 开头)。
    """
    out = []
    for e in entries:
        cf = central.get(e["name"], 0)
        enc = bool(e["flag"] & 1) or bool(cf & 1) \
            or (e["method"] == 0 and e["csize"] == e["usize"] + 12)
        head = data[e["data_start"]:e["data_start"] + 8]
        looks_plain = any(head.startswith(m) for m in MAGICS)
        if not enc:
            status = "plain"          # 未加密, 直接可提取
        elif looks_plain:
            status = "fake"           # 置了加密标志, 但数据仍是明文 -> 伪加密
        else:
            status = "real"           # 真加密
        out.append(dict(status=status, entry=e, head=head))
    return out


def scan_decrypted(path):
    """对解密结果搜 flag。返回 [(label, text_bytes)]。"""
    import stego_core as sc
    from palette_lsb import iter_chunks
    data = open(path, "rb").read()
    print(f"[*] 解密产物: {path} ({len(data)} 字节)")

    hits = []
    for label, text in sc.detect(data):
        hits.append((label, bytes(text)))

    # PNG 调色板 (PLTE) LSB —— 很多 PNG-in-ZIP 题藏在这
    if data[:4] == b"\x89PNG" and b"PLTE" in data:
        plte = None
        for _off, ctype, body, _scrc in iter_chunks(data):
            if ctype == b"PLTE":
                plte = body
                break
        if plte:
            allbits = [b & 1 for b in plte]
            variants = {
                "PLTE全字节LSB/MSB-first": sc.bits_to_bytes(allbits, "msb"),
                "PLTE全字节LSB/LSB-first": sc.bits_to_bytes(allbits, "lsb"),
            }
            for ch, nm in ((0, "R"), (1, "G"), (2, "B")):
                cb = [plte[i] & 1 for i in range(ch, len(plte), 3)]
                variants[f"PLTE{nm}/MSB-first"] = sc.bits_to_bytes(cb, "msb")
                variants[f"PLTE{nm}/LSB-first"] = sc.bits_to_bytes(cb, "lsb")
            for vn, bs in variants.items():
                m = sc.FLAG_RE.search(bs)
                if m:
                    hits.append((vn, m.group(0)))
    return hits


def run_bkcrack(bk, zip_path, entry_name, offset, plaintext, timeout):
    print(f"\n[*] bkcrack 已知明文攻击: -x {offset} <{len(plaintext)//2} 字节已知明文>")
    args = [bk, "-C", zip_path, "-c", entry_name, "-x", str(offset), plaintext]
    print("    " + " ".join(args))
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f"[!] 明文攻击超时 (> {timeout}s)。可换用更大 --timeout。")
        return None
    out = (r.stdout or "") + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")

    m = re.search(r"Keys?:\s*([0-9a-fA-F]{8})\s+([0-9a-fA-F]{8})\s+([0-9a-fA-F]{8})", out)
    if not m and "keys" in out.lower():
        seg = out[out.lower().find("keys"):]
        m = re.search(r"([0-9a-fA-F]{8})\s+([0-9a-fA-F]{8})\s+([0-9a-fA-F]{8})", seg)
    if m:
        keys = list(m.groups())
        print(f"[✓] 恢复内部密钥: {' '.join(keys)}")
        return keys
    print("[x] 未从 bkcrack 输出解析出密钥。可能已知明文不足/位置不对, 或该条目非 ZipCrypto。")
    # 打印尾部便于排查
    tail = "\n".join(out.splitlines()[-15:])
    print("----- bkcrack 输出尾部 -----\n" + tail)
    return None


def decrypt(bk, zip_path, entry_name, keys, out_path, method):
    # method 0 (stored): 用 -d 仅解密, 输出即原文件
    # method 8 (deflate): 用 -D 解密并解压(inflate)
    # 注意: stored 用 -D 会当作压缩流去解压, 把数据损坏(实测得到垃圾而非 PNG)
    flag = "-D" if method == 8 else "-d"
    args = [bk, "-C", zip_path, "-c", entry_name, "-k", *keys, flag, out_path]
    print(f"[*] 解密(method={method}, {flag}) -> " + out_path)
    print("    " + " ".join(args))
    r = subprocess.run(args, capture_output=True, text=True, timeout=600)
    print((r.stdout or "") + (r.stderr or ""))
    if os.path.exists(out_path):
        print(f"[+] 写出 {os.path.getsize(out_path)} 字节")
        return True
    print("[x] 解密未产出文件。")
    return False


def main():
    ap = argparse.ArgumentParser(description="ZIP 真加密明文攻击 (bkcrack)")
    ap.add_argument("zip")
    ap.add_argument("--entry", help="指定条目名(默认选第一个已知明文的真加密条目)")
    ap.add_argument("--plaintext", nargs=2, metavar=("OFFSET", "HEX"),
                    help="手动指定已知明文: OFFSET 与 hex 串(如 --plaintext 0 89504e...)")
    ap.add_argument("--keys", nargs=3, metavar=("K0", "K1", "K2"),
                    help="直接提供内部密钥, 跳过明文攻击(已知密钥时秒级解密)")
    ap.add_argument("--timeout", type=int, default=600,
                    help="明文攻击子进程超时秒数(默认 600)")
    args = ap.parse_args()

    bk = find_bkcrack()
    if not bk:
        print("[!] 找不到 bkcrack 可执行文件。")
        print("    放置位置: ../zipanalyze/tools/bkcrack-1.7.0-win64/bkcrack.exe")
        print("    或设置环境变量 BKRACK 指向 bkcrack(.exe)。")
        return 2

    with open(args.zip, "rb") as fh:
        data = fh.read()
    if data[:2] != b"PK":
        print("[!] 不是 ZIP 文件。")
        return 1

    entries = list(iter_local_entries(data))
    if not entries:
        print("[x] 未解析出任何 ZIP 条目。")
        return 1

    central = parse_central(data)
    print(f"[*] 解析到 {len(entries)} 个条目:")
    classified = classify(entries, data, central)
    real = [c for c in classified if c["status"] == "real"]
    fake = [c for c in classified if c["status"] == "fake"]
    for c in classified:
        tag = {"real": "真加密", "fake": "伪加密", "plain": "未加密"}[c["status"]]
        e = c["entry"]
        print(f"    [{tag}] {e['name']!r}  method={e['method']} "
              f"csize={e['csize']} usize={e['usize']} head={c['head'].hex()}")

    if fake:
        print("\n[注] 检测到伪加密条目, 可用 misc_auto.py 清标志位直接提取; 下面只处理真加密。")

    # 选定攻击目标
    target = None
    pt_offset, pt_hex = None, None
    if args.plaintext:
        pt_offset, pt_hex = args.plaintext
        # 按名字找条目
        for c in classified:
            if c["entry"]["name"] == args.entry or (args.entry is None and c["status"] == "real"):
                target = c
                break
        if target is None and classified:
            target = classified[0]
    else:
        # 自动: 优先选名字扩展名在 KNOWN 里的真加密条目
        for c in real:
            ext = os.path.splitext(c["entry"]["name"])[1].lower()
            if ext in KNOWN:
                target, (pt_offset, pt_hex) = c, KNOWN[ext]
                break
        if target is None and real:
            # 退而求其次: 任意真加密条目, 但需要已知明文 -> 提示
            print("\n[x] 没有自动识别到已知明文的真加密条目(目前只自动支持 PNG)。")
            print("    如果是 PNG/ZIP 内已知文件, 请用 --plaintext OFFSET HEX 指定明文后重试。")
            return 1

    if target is None:
        print("\n[x] 未发现真加密条目, 无需明文攻击。")
        return 0

    e = target["entry"]
    print(f"\n[*] 目标: {e['name']!r} (真加密, method={e['method']})")
    print(f"[*] 已知明文: offset={pt_offset}  hex={pt_hex}")

    if args.keys:
        keys = list(args.keys)
        print(f"[*] 使用提供的密钥(跳过明文攻击): {' '.join(keys)}")
    else:
        keys = run_bkcrack(bk, args.zip, e["name"], pt_offset, pt_hex,
                           max(60, args.timeout - 60))
        if not keys:
            return 1

    out_dir = os.path.join(HERE, "decrypted")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, os.path.basename(e["name"]))
    if not decrypt(bk, args.zip, e["name"], keys, out_path, e["method"]):
        return 1

    # 对解密结果搜 flag
    hits = scan_decrypted(out_path)
    print("\n" + "=" * 56)
    if hits:
        print("[✓] 命中 flag:")
        seen = set()
        for label, text in hits:
            if (label, text) in seen:
                continue
            seen.add((label, text))
            print(f"    [{label}] >>> {bytes(text)!r}")
        return 0
    print("[x] 解密成功, 但解密产物里没直接搜到 flag。")
    print("    可能 flag 在更深处(如解密出的是另一层加密/需要二次解码); 请看上面的扫描输出。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
