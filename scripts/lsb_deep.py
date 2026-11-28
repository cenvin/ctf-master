#!/usr/bin/env python3
# lsb_deep.py - 综合图像 LSB 隐写扫描器 (基于 stego_core)
#   覆盖: RGB/RGBA(含alpha)/P(调色板), 通道序 rgb/bgr, 遍历 row/col, bit 0..7,
#         lsb/msb, 抽样 step, + 自动二次解码(base64/hex/gzip/rot)
# 依赖: pip install pillow
import argparse
import sys

from PIL import Image
import stego_core as sc


def main():
    ap = argparse.ArgumentParser(description="综合图像 LSB 扫描器")
    ap.add_argument("image")
    ap.add_argument("--deep", action="store_true",
                    help="深度模式: 额外扫 bit2-7 + 抽样 step 3/7 (更慢更全)")
    ap.add_argument("--out", help="把整图最低位平面(R/G/B 通道 bit0)导出为 PNG")
    args = ap.parse_args()

    img = Image.open(args.image)
    print(f"[*] {args.image}: mode={img.mode} size={img.size}")

    hits = sc.scan_image(img, deep=args.deep)

    seen = set()
    for ctx, label, text in hits:
        key = (label, text)
        if key in seen:
            continue
        seen.add(key)
        print(f"[HIT] {ctx}: {label}={text!r}")

    if not seen:
        print("[*] 综合 LSB 扫描未命中 flag。")
        print("    仍可能: steghide/outguess/stepic(需外部工具+口令)、频谱图、盲水印/双图、视觉/OCR 层。")
        print("    -> run_stego.py 会继续跑 forensic 等其它层。")

    if args.out:
        # 导出"全通道交织, bit0, MSB 序, 行优先"的原始 LSB 字节流 (CTF 最常用)
        if img.mode == "P":
            base = sc.plane_bits(img, 0, None, "row")
        elif img.mode in ("RGBA", "LA"):
            base = sc.plane_bits(img, 0, [0, 1, 2, 3], "row")
        else:
            base = sc.plane_bits(img.convert("RGB"), 0, [0, 1, 2], "row")
        stream = sc.bits_to_bytes(base, "msb")
        with open(args.out, "wb") as fh:
            fh.write(stream)
        print(f"[+] 原始 LSB 字节流({len(stream)}B) -> {args.out}")

    return 0 if seen else 1


if __name__ == "__main__":
    sys.exit(main())
