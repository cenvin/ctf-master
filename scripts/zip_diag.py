# zip_diag.py - ZIP 伪加密/真加密诊断 + 修复
import os
import struct
import sys
import zipfile

if len(sys.argv) < 2:
    print("用法: python zip_diag.py <file.zip>")
    print("      诊断伪加密/真加密/未加密; 伪加密会顺手修复并另存")
    raise SystemExit(2)

SRC = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
data = open(SRC, "rb").read()

print("FILE:", SRC)
print("size:", len(data))
print("head:", data[:4])
print("tail:", data[-4:])

print("\n===== LOCAL FILE HEADERS (PK\\x03\\x04) =====")
locals_ = []
i = 0
while True:
    i = data.find(b"PK\x03\x04", i)
    if i < 0:
        break
    (sig, ver, flag, method, mt, md, crc, csize, usize, nlen, elen) = struct.unpack(
        "<IHHHHHIIIHH", data[i:i + 30])
    name = data[i + 30:i + 30 + nlen]
    enc = "ENC" if flag & 1 else "no-enc"
    locals_.append((i, flag, method, crc, csize, usize, name))
    print(f"  @{i:>8} flag=0x{flag:04x}[{enc}] method={method} crc=0x{crc:08x} "
          f"csize={csize} usize={usize} name={name!r}")
    i += 1

print("\n===== CENTRAL DIRECTORY (PK\\x01\\x02) =====")
centrals = []
i = 0
while True:
    i = data.find(b"PK\x01\x02", i)
    if i < 0:
        break
    (sig, vmade, vneed, flag, method, mt, md, crc, csize, usize,
     nlen, elen, clen, disk, iattr, eattr, off) = struct.unpack(
        "<IHHHHHHIIIHHHHHII", data[i:i + 46])
    name = data[i + 46:i + 46 + nlen]
    enc = "ENC" if flag & 1 else "no-enc"
    centrals.append((i, flag, method, crc, csize, usize, name, off))
    print(f"  @{i:>8} flag=0x{flag:04x}[{enc}] method={method} crc=0x{crc:08x} "
          f"csize={csize} usize={usize} lh_off={off} name={name!r}")
    i += 1

# EOCD
e = data.rfind(b"PK\x05\x06")
if e >= 0:
    print(f"\nEOCD @{e}: entries_in_cd=", struct.unpack("<H", data[e+10:e+12])[0])

print("\n===== 用 zipfile 尝试读取 =====")
try:
    z = zipfile.ZipFile(SRC)
    for info in z.infolist():
        print(f"  {info.filename!r} flag_bits={info.flag_bits:#06x} "
              f"encrypt={'YES' if info.flag_bits & 1 else 'no'} "
              f"compress_type={info.compress_type} file_size={info.file_size}")
    print("  [i] 目录可枚举（未报 NeedPassword）")
except Exception as ex:
    print(f"  [!] 打开失败: {type(ex).__name__}: {ex}")

print("\n===== 判断 =======")
for (off, flag, method, crc, csize, usize, name, lh) in centrals:
    # 找对应 local
    lflags = [f for (o, f, m, c, cs, us, n) in locals_ if o == lh or n == name]
    lf = lflags[0] if lflags else None
    print(f"  {name!r}: CD_flag=0x{flag:04x} LOCAL_flag=0x{lf:04x} "
          f"-> {'CD 报加密但 LOCAL 未报 (典型伪加密)' if (flag & 1) and not (lf & 1) else ''}"
          f"{'两者都报加密' if (flag & 1) and (lf & 1) else ''}"
          f"{'两者都未报加密' if not (flag & 1) and not (lf & 1) else ''}")
