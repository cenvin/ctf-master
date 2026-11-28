#!/usr/bin/env python3
# forensic_scan.py - CTF 文件取证: 类型识别 / 字符串 / 附加数据雕刻 / EXIF / PNG-IEND 后数据
# 增强(2026-09-24): IEND 后追加数据 & 内嵌 ZIP/GZIP/RAR 自动解压并搜 flag
# 依赖: pip install pillow (仅 EXIF 需要; 其他为纯标准库)
import argparse
import io
import re
import sys
import zipfile
import gzip
import zlib

from PIL import Image

# 检测标准统一从 stego_core 导入, 避免与 LSB 层正则漂移导致漏检/误检
from stego_core import FLAG_RE as _FLAG_RE

# 常见文件魔数 -> 名称 (用于类型识别与附加数据雕刻)
MAGICS = {
    b"\x89PNG\r\n\x1a\n": "PNG",
    b"\xff\xd8\xff": "JPEG",
    b"GIF87a": "GIF",
    b"GIF89a": "GIF",
    b"BM": "BMP",
    b"%PDF": "PDF",
    b"PK\x03\x04": "ZIP",
    b"PK\x05\x06": "ZIP(空)",
    b"PK\x07\x08": "ZIP(分卷)",
    b"\x7fELF": "ELF",
    b"Rar!\x1a\x07": "RAR",
    b"7z\xbc\xaf'\x1c": "7Z",
    b"\x1f\x8b": "GZIP",
    b"BZh": "BZIP2",
    b"ID3": "MP3(ID3)",
    b"OggS": "OGG",
    b"RIFF": "RIFF",
    b"MZ": "PE/EXE",
    b"\xca\xfe\xba\xbe": "JAVA/class",
}

# 前缀无关 flag 搜索 (已改为从 stego_core 导入, 见文件顶部)



def identify(data, off=0):
    for magic, name in MAGICS.items():
        if data[off : off + len(magic)] == magic:
            return name
    return None


def strings(data, minlen=6):
    pat = re.compile(rb"[ -~]{%d,}" % minlen)
    return pat.findall(data)


def carve(data):
    hits = []
    for magic, name in MAGICS.items():
        start = 0
        while True:
            i = data.find(magic, start)
            if i == -1:
                break
            if i != 0:
                hits.append((i, name))
            start = i + 1
    return sorted(hits)


def trailing_data(data):
    """多格式通用: 检测"合法结束标记之后还有数据"(文件尾藏数据)。

    返回 (fmt, off, trailing_bytes) 或 None。
    覆盖: PNG(IEND) / JPEG(FFD9) / GIF(0x3B) / BMP(声明长度) / RIFF(声明长度)。
    """
    # PNG: IEND 块结束 (len4+type4+crc4)
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        i = data.rfind(b"IEND")
        if i != -1:
            off = i + 8
            return ("PNG", off, data[off:])
    # JPEG: 最后一个 EOI 0xFFD9
    if data[:3] == b"\xff\xd8\xff":
        i = data.rfind(b"\xff\xd9")
        if i != -1:
            off = i + 2
            return ("JPEG", off, data[off:])
    # GIF: 结尾应为 0x3B, 若其后还有字节即为追加
    if data[:4] in (b"GIF8",):
        i = data.rfind(b"\x3b")
        if i != -1:
            off = i + 1
            return ("GIF", off, data[off:])
    # BMP: 文件头 offset 2..6 为声明文件大小(小端)
    if data[:2] == b"BM" and len(data) >= 6:
        size = int.from_bytes(data[2:6], "little")
        if 0 < size <= len(data):
            return ("BMP", size, data[size:])
    # RIFF (WAV/AVI): offset 4..8 为 RIFF 块大小, 实际文件 = size+8
    if data[:4] == b"RIFF" and len(data) >= 8:
        size = int.from_bytes(data[4:8], "little") + 8
        if 0 < size <= len(data):
            return ("RIFF", size, data[size:])
    return None


def exif(path):
    try:
        im = Image.open(path)
        ex = im.getexif()
        return {k: str(v)[:200] for k, v in ex.items()}
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}


def try_decompress(blob):
    """对一段数据尝试 gzip / zlib 解压, 返回解压后 bytes 或 None。"""
    for fn in (
        lambda d: gzip.decompress(d),
        lambda d: zlib.decompress(d),
        lambda d: zlib.decompress(d, -15),
    ):
        try:
            return fn(blob)
        except Exception:
            pass
    return None


def explore_container(data, off, name):
    """对 ZIP/GZIP 容器尝试解包, 返回 [(member, content_bytes)] 或 None。"""
    if name and name.startswith("ZIP"):
        end = data.find(b"PK\x05\x06", off)
        if end == -1:
            return None
        blob = data[off : end + 22]
        try:
            zf = zipfile.ZipFile(io.BytesIO(blob))
            out = []
            for zi in zf.infolist():
                try:
                    out.append((zi.filename, zf.read(zi)))
                except Exception as e:
                    out.append((zi.filename, b"err:" + str(e).encode()))
            return out
        except Exception:
            return None
    if name == "GZIP":
        try:
            return [("gzip", gzip.decompress(data[off:]))]
        except Exception:
            return None
    return None


def search_flag(blob):
    m = _FLAG_RE.search(blob)
    return m.group(0) if m else None


def main():
    ap = argparse.ArgumentParser(description="CTF 文件取证扫描")
    ap.add_argument("file")
    ap.add_argument("-m", "--minlen", type=int, default=6)
    ap.add_argument("--strings", action="store_true", help="完整导出可打印字符串")
    args = ap.parse_args()

    with open(args.file, "rb") as f:
        data = f.read()
    print(f"[*] {args.file}: {len(data)} 字节")
    print(f"[*] 头部魔数: {identify(data, 0) or '未知'}")

    # ---- 文件尾追加数据(多格式): 识别 + 解包 / 搜 flag ----
    td = trailing_data(data)
    if td:
        fmt, off, trailing = td
        print(f"[*] {fmt} 结束标记位于 {off}; 之后还有 {len(trailing)} 字节")
        if trailing:
            tname = identify(trailing, 0)
            print(f"[*] 追加数据头: {tname or '未知'}")
            explored = explore_container(trailing, 0, tname)
            if explored:
                print("    [+] 解包成功, 成员:")
                for fn, content in explored:
                    fl = search_flag(content)
                    tag = f"  <== FLAG: {fl!r}" if fl else ""
                    print(f"      {fn}: {len(content)} bytes{tag}")
            else:
                fl = search_flag(trailing)
                if fl:
                    print(f"    [+] 追加数据内含 flag: {fl!r}")
                for v in re.findall(rb"[ -~]{6,}", trailing)[:5]:
                    print(f"    [ascii] {v.decode('latin1')}")

    # ---- 内嵌魔数: 仅对容器类尝试解包(解不出=随机噪声, 跳过) ----
    hits = carve(data)
    if hits:
        print("[*] 内嵌魔数签名 (偏移: 类型):")
        shown = 0
        for off, name in hits:
            if shown >= 30:
                break
            print(f"    {off}: {name}")
            shown += 1
            if name and (name.startswith("ZIP") or name == "GZIP"):
                explored = explore_container(data, off, name)
                if explored:
                    for fn, content in explored:
                        fl = search_flag(content)
                        tag = f"  <== FLAG: {fl!r}" if fl else ""
                        print(f"      [解包] {fn}: {len(content)} bytes{tag}")
    else:
        print("[*] 除偏移 0 外未发现内嵌魔数签名")

    ex = exif(args.file)
    if ex and "error" not in ex:
        print("[*] EXIF:")
        for k, v in list(ex.items())[:20]:
            print(f"    {k}: {v}")
    elif ex.get("error"):
        print(f"[*] EXIF: {ex['error']}")

    if args.strings:
        print("[*] 字符串:")
        for s in strings(data, args.minlen)[:200]:
            print("   ", s.decode("latin1"))
    else:
        ss = strings(data, args.minlen)
        flaglike = [
            s
            for s in ss
            if b"flag" in s.lower() or b"ctf" in s.lower() or b"key" in s.lower()
        ]
        if flaglike:
            print("[*] flag/key 相关字符串:")
            for s in flaglike[:30]:
                print("    ", s.decode("latin1"))


if __name__ == "__main__":
    main()
