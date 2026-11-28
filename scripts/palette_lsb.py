#!/usr/bin/env python3
# palette_lsb.py - PNG 调色板(PLTE) LSB 隐写提取 + PLTE CRC 修复
#
# 适用: PNG color type 3 (indexed / palette)。RGB 真彩图没有 PLTE, 请用 lsb_deep.py。
# 为什么单独一个脚本: Pillow 的 convert("RGB") 会把调色板展开成像素,
#   调色板自身的 LSB 就丢了 —— lsb_image/lsb_deep 都覆盖不到这一层。
#
# 典型特征(实战 2026-09-25 flagpng.zip):
#   - IHDR color type = 3
#   - PLTE chunk 的 CRC 校验失败 (出题人改了调色板字节但没同步 CRC)
#   - Pillow 因此直接 UnidentifiedImageError 拒打开 -> 这本身就是强信号
#
# 用法:
#   python palette_lsb.py <png>              # 提取并搜 flag
#   python palette_lsb.py <png> --fix out.png  # 同时修复 PLTE CRC 输出可打开的图
import argparse
import os
import re
import struct
import sys
import zlib

FLAG_RE = re.compile(
    rb"[A-Za-z0-9_]{2,16}\{[ -~]{4,300}\}"
    rb"|[Ff][Ll][Aa][Gg]\[[^\]\r\n]{1,300}\]"
)


def iter_chunks(data):
    """yield (offset, type_bytes, data_bytes, stored_crc)"""
    i = 8
    while i + 12 <= len(data):
        ln = struct.unpack(">I", data[i:i + 4])[0]
        ct = data[i + 4:i + 8]
        body = data[i + 8:i + 8 + ln]
        scrc = struct.unpack(">I", data[i + 8 + ln:i + 12 + ln])[0]
        yield i, ct, body, scrc
        i += 12 + ln
        if ct == b"IEND":
            break


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        b = 0
        for j in range(8):
            if msb:
                b = (b << 1) | bits[i + j]
            else:
                b |= bits[i + j] << j
        out.append(b)
    return bytes(out)


def head_ascii(b, n=64):
    return "".join(chr(c) if 32 <= c < 127 else "." for c in b[:n])


def main():
    ap = argparse.ArgumentParser(description="PNG 调色板 LSB 提取 / PLTE CRC 修复")
    ap.add_argument("png")
    ap.add_argument("--fix", help="修复 PLTE CRC 后写出的 PNG 路径")
    args = ap.parse_args()

    data = open(args.png, "rb").read()
    print(f"[*] {args.png}: {len(data)} 字节")

    # IHDR 信息
    w, h, bd, ct, comp, filt, inter = struct.unpack(">IIBBBBB", data[16:29])
    ct_name = {0: "灰度", 2: "RGB真彩", 3: "调色板(indexed)",
               4: "灰度+alpha", 6: "RGBA"}.get(ct, "?")
    print(f"[*] {w}x{h} bitdepth={bd} colortype={ct} ({ct_name})")
    if ct != 3:
        print("[!] 非调色板图 (无 PLTE)。真彩图请用 lsb_deep.py。")

    # 找 PLTE / 检查 CRC
    plte = None
    plte_off = None
    print("\n===== chunk 校验 =====")
    for off, ctype, body, scrc in iter_chunks(data):
        ccrc = zlib.crc32(data[off + 4:off + 8 + len(body)]) & 0xFFFFFFFF
        ok = scrc == ccrc
        mark = "  " if ok else "❌"
        print(f"  {mark} {ctype.decode('latin1')} @{off} len={len(body)}")
        if not ok and ctype == b"PLTE":
            print(f"      ^ PLTE CRC 被破坏 -> 调色板被改过, 强隐写信号")
        if ctype == b"PLTE":
            plte = body
            plte_off = off

    if plte is None:
        print("\n[x] 该文件没有 PLTE chunk。")
        return 1

    print(f"\n===== PLTE LSB 提取 ({len(plte)} 字节 = {len(plte)//3} 项) =====")
    print("前 8 项最低位:",
          "".join(str(plte[i] & 1) for i in range(24)))

    variants = {}
    allbits = [b & 1 for b in plte]
    variants["全部字节 LSB / MSB-first"] = bits_to_bytes(allbits, True)
    variants["全部字节 LSB / LSB-first"] = bits_to_bytes(allbits, False)
    for ch, name in ((0, "R"), (1, "G"), (2, "B")):
        cb = [plte[i] & 1 for i in range(ch, len(plte), 3)]
        variants[f"仅{name}通道 / MSB-first"] = bits_to_bytes(cb, True)
        variants[f"仅{name}通道 / LSB-first"] = bits_to_bytes(cb, False)

    hits = []
    for name, bs in variants.items():
        m = FLAG_RE.search(bs)
        line = f"  {name:<28} {head_ascii(bs)!r}"
        if m:
            line += f"   🎯 {m.group(0)!r}"
            hits.append((name, m.group(0)))
        print(line)

    if hits:
        print("\n" + "=" * 56)
        print("[✓] 命中 flag:")
        for n, f in hits:
            print(f"    {n}: {f.decode('latin1')}")
    else:
        print("\n[x] 未直接命中 flag (可尝试其它位平面或先 --fix 再看图)。")

    # 修复 PLTE CRC
    if args.fix:
        fixed = bytearray(data)
        fixed_crc = zlib.crc32(
            data[plte_off + 4:plte_off + 8 + len(plte)]) & 0xFFFFFFFF
        old = struct.unpack(">I", data[plte_off + 8 + len(plte):
                                      plte_off + 12 + len(plte)])[0]
        fixed[plte_off + 8 + len(plte):plte_off + 12 + len(plte)] = \
            struct.pack(">I", fixed_crc)
        open(args.fix, "wb").write(bytes(fixed))
        print(f"\n[+] PLTE CRC 0x{old:08X} -> 0x{fixed_crc:08X}")
        print(f"[+] 已写出可打开的 PNG -> {args.fix}")

    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main())
