#!/usr/bin/env python3
# _vis_enhance.py - 视觉增强: 通道分离 / 对比度 / LSB 位平面 / 双图差分
import os
import sys

if len(sys.argv) < 2:
    print("用法: python _vis_enhance.py <img1> [img2]")
    print("      给两张图时额外做双图差分 / XOR(「两张图找不同」类题目)")
    raise SystemExit(2)

try:
    from PIL import Image, ImageChops, ImageOps
except ImportError:
    print("[!] 本脚本需要 Pillow, 请先安装: python -m pip install pillow",
          file=sys.stderr)
    raise SystemExit(3)

A = sys.argv[1]
B = sys.argv[2] if len(sys.argv) > 2 else None
# 产物写到第一张图同级的 _vis 目录, 不污染源目录
OUT = os.path.join(os.path.dirname(os.path.abspath(A)), "_vis")
os.makedirs(OUT, exist_ok=True)

def save(img, name):
    p = os.path.join(OUT, name)
    img.save(p)
    print("saved", p, img.size, img.mode)

for tag, path in (("1", A), ("2", B)):
    im = Image.open(path).convert("RGB")
    r, g, b = im.split()
    save(r, f"{tag}_R.png")
    save(g, f"{tag}_G.png")
    save(b, f"{tag}_B.png")
    # 对比度拉伸
    save(ImageOps.autocontrast(im), f"{tag}_auto.png")
    save(ImageOps.equalize(im), f"{tag}_eq.png")
    # LSB 位平面 (x255 放大可视化)
    for ch, chimg in (("R", r), ("G", g), ("B", b)):
        lsb = chimg.point(lambda v: 255 if (v & 1) else 0)
        save(lsb, f"{tag}_{ch}_lsb.png")
    # bit1 平面
    b1 = r.point(lambda v: 255 if (v & 2) else 0)
    save(b1, f"{tag}_R_bit1.png")

# 双图差分: 统一到较小尺寸再作差
if B:
    ia = Image.open(A).convert("RGB")
    ib = Image.open(B).convert("RGB")
    w = min(ia.width, ib.width)
    h = min(ia.height, ib.height)
    ia2 = ia.resize((w, h))
    ib2 = ib.resize((w, h))
    diff = ImageChops.difference(ia2, ib2)
    save(ImageOps.autocontrast(diff), "diff_auto.png")

    # 双图 XOR
    xor = ImageChops.logical_xor(ia2.convert("1"), ib2.convert("1"))
    save(ImageOps.autocontrast(xor.convert("L")), "xor_gray.png")
else:
    print("[*] 未提供第二张图, 跳过双图差分 / XOR")
print("done")
