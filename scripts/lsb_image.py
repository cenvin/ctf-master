#!/usr/bin/env python3
# lsb_image.py - CTF 图片 LSB 隐写提取器 (PNG/BMP/GIF/JPG 经 Pillow)
# 依赖: pip install pillow
import argparse
import re
import sys

from PIL import Image

# 检测标准统一从 stego_core 导入, 避免多份正则漂移导致漏检/误检
from stego_core import FLAG_RE


def load(path):
    return Image.open(path).convert("RGB")


def channel_count(img):
    first = img.getdata()[0]
    return len(first) if isinstance(first, (tuple, list)) else 1


def collect_bits(img, channels, bit):
    bits = []
    for p in img.getdata():
        for c in channels:
            bits.append((p[c] >> bit) & 1)
    return bits


def bits_to_bytes(bits, order):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for j in range(8):
            b = bits[i + j]
            if order == "msb":
                byte = (byte << 1) | b
            else:  # lsb-first: 第一个 bit 进最低位
                byte |= b << j
        out.append(byte)
    return bytes(out)


def looks_text(b):
    try:
        s = b.decode("utf-8")
    except UnicodeDecodeError:
        return False, None
    if not s:
        return False, None
    printable = sum(1 for ch in s if ch.isprintable() or ch in "\n\r\t")
    return printable / len(s) > 0.85, s


def find_flag(b):
    m = FLAG_RE.search(b)
    return m.group(0) if m else None


def extract(img, channels, bit, order):
    return bits_to_bytes(collect_bits(img, channels, bit), order)


def head_ascii(data, maxlen=200):
    n = 0
    for c in data:
        if 32 <= c < 127 or c in (9, 10, 13):
            n += 1
        else:
            break
        if n >= maxlen:
            break
    return data[:n].decode("latin1")


def sweep(path, max_preview=200):
    img = load(path)
    n = channel_count(img)
    print(f"[*] {path}: mode={img.mode} size={img.size} channels={n}")
    found = False
    combos = [([c], f"ch{c}") for c in range(n)]
    combos.append((list(range(n)), "all"))  # 关键: RGB 交织也必须试
    for chs, label in combos:
        for bit in (0, 1):
            for order in ("lsb", "msb"):
                data = extract(img, chs, bit, order)
                f = find_flag(data)
                if f:
                    print(f"[HIT] {label} bit={bit} order={order}: {f!r}")
                    found = True
                    continue
                # 头部明文段(明文在流最开头、后面跟噪声的题)
                hs = head_ascii(data)
                if len(hs.strip()) >= 12 and "{" in hs and "}" in hs:
                    print(f"[HEAD] {label} bit={bit} order={order}: {hs!r}")
                    found = True
                    continue
                ok, s = looks_text(data)
                if ok and s and s.strip():
                    print(f"[TEXT] {label} bit={bit} order={order}: {s[:max_preview]!r}")
                    found = True
    if not found:
        print(
            "[*] LSB(bit0/1, 单通道+交织) 未发现 flag/可读文本。"
            "可整图导出二进制手动看: lsb_image.py <file> -c all -O lsb --out out.bin；"
            "或跑 lsb_deep.py 扫 bit0-7 + --dump-head。"
        )
    return found


def main():
    ap = argparse.ArgumentParser(description="CTF 图片 LSB 提取器")
    ap.add_argument("image")
    ap.add_argument(
        "-c", "--channels", default="sweep", help="0/1/2 或 'all' 或 'sweep'(默认扫描)"
    )
    ap.add_argument(
        "-b", "--bit", type=int, default=0, help="比特平面 0..7 (默认 0 = 最低位 LSB)"
    )
    ap.add_argument("-O", "--order", default="lsb", choices=["lsb", "msb"])
    ap.add_argument("-o", "--out", help="将提取出的原始字节写入文件")
    ap.add_argument("--preview", type=int, default=200)
    args = ap.parse_args()

    img = load(args.image)
    if args.channels == "sweep":
        sweep(args.image, args.preview)
        return
    if args.channels == "all":
        chs = list(range(channel_count(img)))
    else:
        chs = [int(x) for x in args.channels.split(",")]
    data = extract(img, chs, args.bit, args.order)
    if args.out:
        with open(args.out, "wb") as f:
            f.write(data)
        print(f"[+] 写出 {len(data)} 字节 -> {args.out}")
    else:
        f = find_flag(data)
        if f:
            print(f"[HIT] {f!r}")
        else:
            ok, s = looks_text(data)
            if ok:
                print(s)
            else:
                sys.stdout.buffer.write(data)
                print(f"\n[+] {len(data)} 字节 (二进制; 用 -o 保存)")


if __name__ == "__main__":
    main()
