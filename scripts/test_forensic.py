#!/usr/bin/env python3
# test_forensic.py - 取证回归: PNG+末尾ZIP / JPEG+末尾明文
import io
import os
import sys
import zipfile
import contextlib
from PIL import Image
import forensic_scan as fs

HERE = os.path.dirname(os.path.abspath(__file__))
FLAG_A = b"flag{forensic_zip_carve_2026}"
FLAG_B = b"flag{jpg_trailing_secret}"


def run_fs(path):
    buf = io.StringIO()
    sys.argv = ["forensic_scan.py", path]
    with contextlib.redirect_stdout(buf):
        fs.main()
    return buf.getvalue()


# 案例 1: PNG + 末尾 ZIP(含 flag)
img = Image.new("RGB", (16, 16), (10, 20, 30))
pb = io.BytesIO(); img.save(pb, "PNG")
zo = io.BytesIO()
with zipfile.ZipFile(zo, "w") as z:
    z.writestr("secret.txt", FLAG_A)
p1 = os.path.join(HERE, "_t_pngzip.png")
open(p1, "wb").write(pb.getvalue() + zo.getvalue())
o1 = run_fs(p1)
os.remove(p1)

# 案例 2: JPEG + 末尾明文
jb = io.BytesIO(); img.save(jb, "JPEG", quality=70)
p2 = os.path.join(HERE, "_t_jpgtail.jpg")
open(p2, "wb").write(jb.getvalue() + b"---flag IS " + FLAG_B)
o2 = run_fs(p2)
os.remove(p2)

a = FLAG_A.decode() in o1
b = FLAG_B.decode() in o2
print(f"[{'PASS' if a else 'FAIL'}] PNG+末尾ZIP 自动解包 -> flag")
print(f"[{'PASS' if b else 'FAIL'}] JPEG+末尾明文 自动识别 -> flag")
print("\n==== RESULT:", "ALL PASS" if (a and b) else "SOME FAIL", "====")
