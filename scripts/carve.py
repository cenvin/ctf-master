#!/usr/bin/env python3
# carve.py - 文件签名 carving (纯 stdlib, 轻量 binwalk)
# 扫描字节流中的已知魔数, 切出 PNG/GIF/JPG/ZIP/GZIP/PDF/ELF/RAR/7z/BMP/PE/OGG/WAV 等。
# 用法: python carve.py <input.bin> [-o outdir]
import argparse
import os
import sys

# (魔数, 结束标记或 None, 默认切出大小)
SIGNATURES = {
    "png":  (b"\x89PNG\r\n\x1a\n", b"IEND\xaeB`\x82", 10 * 1024 * 1024),
    "gif":  (b"GIF87a", b"\x00;", 5 * 1024 * 1024),
    "gif89":(b"GIF89a", b"\x00;", 5 * 1024 * 1024),
    "jpg":  (b"\xff\xd8\xff", b"\xff\xd9", 10 * 1024 * 1024),
    "zip":  (b"PK\x03\x04", b"PK\x05\x06", 20 * 1024 * 1024),
    "gz":   (b"\x1f\x8b\x08", None, 5 * 1024 * 1024),
    "pdf":  (b"%PDF-", b"%%EOF", 20 * 1024 * 1024),
    "elf":  (b"\x7fELF", None, 20 * 1024 * 1024),
    "rar":  (b"Rar!\x1a\x07", None, 20 * 1024 * 1024),
    "7z":   (b"7z\xbc\xaf\x27\x1c", None, 20 * 1024 * 1024),
    "bmp":  (b"BM", None, 10 * 1024 * 1024),
    "mz":   (b"MZ", None, 20 * 1024 * 1024),
    "ogg":  (b"OggS", None, 10 * 1024 * 1024),
    "wav":  (b"RIFF", b"WAVE", 10 * 1024 * 1024),
}


def carve(data, outdir, max_files=2000):
    os.makedirs(outdir, exist_ok=True)
    carved = []  # (offset, end, type)
    results = []
    for ftype, (magic, endmark, default_size) in SIGNATURES.items():
        start = 0
        while True:
            idx = data.find(magic, start)
            if idx == -1:
                break
            start = idx + 1
            # 跳过已覆盖区域
            if any(o <= idx < e for o, e, _ in carved):
                continue
            if endmark:
                em = data.find(endmark, idx + len(magic))
                if em != -1:
                    end = em + len(endmark)
                else:
                    end = min(idx + default_size, len(data))
            else:
                # 切到下一个已知魔数或默认大小
                nxt = len(data)
                for _, (m2, _, _) in SIGNATURES.items():
                    p = data.find(m2, idx + len(magic))
                    if p != -1 and p < nxt:
                        nxt = p
                end = min(nxt, idx + default_size, len(data))
            chunk = data[idx:end]
            if len(chunk) < len(magic):
                continue
            carved.append((idx, end, ftype))
            fname = os.path.join(outdir, f"{ftype}_{idx:08x}.bin")
            with open(fname, "wb") as f:
                f.write(chunk)
            results.append((idx, len(chunk), ftype, fname))
            if len(results) >= max_files:
                return results
    return results


def main():
    ap = argparse.ArgumentParser(description="文件签名 carving (轻量 binwalk)")
    ap.add_argument("input")
    ap.add_argument("-o", "--outdir", default="carved")
    args = ap.parse_args()
    with open(args.input, "rb") as f:
        data = f.read()
    print(f"[*] 扫描 {len(data)} 字节, 魔数表 {len(SIGNATURES)} 种")
    res = carve(data, args.outdir)
    if not res:
        print("[~] 未发现已知文件签名。")
        return 1
    print(f"[✓] 切出 {len(res)} 个片段 -> {args.outdir}/")
    for off, size, ftype, fname in res:
        print(f"    {ftype:6} @0x{off:08x}  {size:>9} bytes  {os.path.basename(fname)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
