#!/usr/bin/env python3
# test_misc.py - 验证 misc_auto 的各路解法
import base64
import codecs
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image
import stego_core as sc
import misc_auto as ma

FLAG = b"flag{misc_codec_test}"
FAIL = 0


def check(name, ok, extra=""):
    global FAIL
    FAIL += not ok
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({extra})" if extra else ""))


def has_flag(chain):
    return any(FLAG in bytes(f) for _, f in chain)


# --- 1) 编码链 ---
check("编码链 base64", has_flag(ma.codec_chain(base64.b64encode(FLAG))))
check("编码链 hex", has_flag(ma.codec_chain(base64.b16encode(FLAG))))
check("编码链 rot13", has_flag(ma.codec_chain(codecs.encode(FLAG.decode(), "rot13").encode())))
check("编码链 caesar+5", has_flag(ma.codec_chain(ma._rot(FLAG.decode(), 5).encode())))
check("编码链 多层(base64套rot13)",
      has_flag(ma.codec_chain(base64.b64encode(codecs.encode(FLAG.decode(), "rot13").encode()))))

# --- 2) 零宽字符 ---
def zw_encode(payload):
    out = []
    for b in payload:
        for i in range(7, -1, -1):
            out.append("\u200b" if not (b >> i) & 1 else "\u200c")
    return "".join(out)


text = "正常文本内容" + zw_encode(FLAG) + "正常结尾"
zw = ma.zero_width(text)
check("零宽字符还原", zw is not None and FLAG in zw, repr(zw)[:60] if zw else "None")

# --- 3) PNG 宽高 CRC 爆破 ---
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp_sz.png")
im = Image.new("RGB", (200, 100), (10, 20, 30))
im.save(p)
raw = bytearray(open(p, "rb").read())
raw[20:24] = struct.pack(">I", 50)  # 篡改高度, 不改 CRC(真实 CTF 场景)
hits = ma.png_size_bruteforce(bytes(raw))
check("PNG 高度 CRC 爆破", any(a == "height" and v == 100 for a, v, _ in hits),
      str(hits))
os.remove(p)

# --- 4) GIF 分帧 ---
gp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp_f.gif")
frames = [Image.new("P", (40, 40)) for _ in range(3)]
for i, f in enumerate(frames):
    f.putpalette([0, 0, 0, 255, 0, 0, 0, 255, 0] + [0] * 741)
    for x in range(40):
        for y in range(40):
            f.putpixel((x, y), i % 3)
frames[0].save(gp, save_all=True, append_images=frames[1:], duration=[100, 300, 100], loop=0)
od = gp + "_frames"
info = ma.gif_frames(gp, od)
check("GIF 分帧导出", len(info) == 3, f"{len(info)} 帧")
check("GIF 帧延时读取", [d for _, d, _, _ in info] == [100, 300, 100],
      str([d for _, d, _, _ in info]))
import shutil
shutil.rmtree(od, ignore_errors=True)
os.remove(gp)

# --- 5) 双图 XOR ---
a = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp_a.png")
b = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp_b.png")
xo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp_x.png")
ia = Image.new("RGB", (60, 60), (random_seed := 123 % 256, 45, 67))
ib = Image.new("RGB", (60, 60), (200, 210, 220))
ia.save(a)
ib.save(b)
out, extra = ma.xor_images(a, b, xo)
check("双图 XOR 执行", out is not None and os.path.exists(xo))
for f in (a, b, xo):
    os.remove(f)

print()
print("==== RESULT: " + ("ALL PASS" if FAIL == 0 else f"{FAIL} FAILED") + " ====")
sys.exit(1 if FAIL else 0)
