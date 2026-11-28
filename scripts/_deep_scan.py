#!/usr/bin/env python3
# _deep_scan.py - 深度结构扫描: 段/签名/字符串/SOI-EOI/尾部/熵
import os, re, struct, math, sys

if len(sys.argv) < 2:
    print("用法: python _deep_scan.py <file> [file2 ...]")
    print("      深度结构扫描: 段/签名/字符串/SOI-EOI/尾部数据/熵")
    raise SystemExit(2)

FILES = {os.path.basename(p): p for p in sys.argv[1:]}

MARKERS = {
    0xD8: "SOI", 0xD9: "EOI", 0xDA: "SOS", 0xDB: "DQT", 0xC4: "DHT",
    0xC0: "SOF0", 0xC1: "SOF1", 0xC2: "SOF2(progressive)", 0xC3: "SOF3",
    0xC5: "SOF5", 0xC6: "SOF6", 0xC7: "SOF7", 0xC9: "SOF9", 0xCA: "SOF10",
    0xCB: "SOF11", 0xCD: "SOF13", 0xCE: "SOF14", 0xCF: "SOF15",
    0xDD: "DRI", 0xFE: "COM(comment)",
    0xE0: "APP0", 0xE1: "APP1(EXIF/XMP)", 0xE2: "APP2(ICC)", 0xE3: "APP3",
    0xE4: "APP4", 0xE5: "APP5", 0xE6: "APP6", 0xE7: "APP7", 0xE8: "APP8",
    0xE9: "APP9", 0xEA: "APP10", 0xEB: "APP11", 0xEC: "APP12", 0xED: "APP13(IPTC)",
    0xEE: "APP14", 0xEF: "APP15",
}

SIGS = {
    b"\xff\xd8\xff": "JPEG", b"\x89PNG\r\n\x1a\n": "PNG", b"GIF8": "GIF",
    b"PK\x03\x04": "ZIP", b"PK\x05\x06": "ZIP(eocd)", b"Rar!\x1a\x07": "RAR",
    b"7z\xbc\xaf\x27\x1c": "7z", b"%PDF": "PDF", b"\x1f\x8b\x08": "GZIP",
    b"ustar": "TAR", b"\x42\x4d": "BMP", b"RIFF": "RIFF/WAV/AVI",
    b"\x00\x00\x01\x00": "ICO", b"\x49\x49\x2a\x00": "TIFF(le)", b"\x4d\x4d\x00\x2a": "TIFF(be)",
    b"OggS": "OGG", b"\x1a\x45\xdf\xa3": "MKV/WebM", b"ftyp": "MP4/MOV",
    b"BZh": "BZIP2", b"\xfd7zXZ\x00": "XZ", b"SQLite format 3": "SQLite",
}

def ascii_runs(b, minlen=5):
    out = []
    cur = bytearray()
    for c in b:
        if 32 <= c < 127:
            cur.append(c)
        else:
            if len(cur) >= minlen:
                out.append(bytes(cur).decode("latin1"))
            cur = bytearray()
    if len(cur) >= minlen:
        out.append(bytes(cur).decode("latin1"))
    return out

def utf16_runs(b, minlen=4):
    out = []
    for off in (0, 1):
        cur = ""
        for i in range(off, len(b) - 1, 2):
            lo, hi = b[i], b[i + 1]
            if hi == 0 and 32 <= lo < 127:
                cur += chr(lo)
            else:
                if len(cur) >= minlen:
                    out.append((off, cur))
                cur = ""
        if len(cur) >= minlen:
            out.append((off, cur))
    return out

def entropy(b):
    if not b:
        return 0.0
    from collections import Counter
    c = Counter(b)
    n = len(b)
    return -sum((v / n) * math.log2(v / n) for v in c.values())

for name, path in FILES.items():
    data = open(path, "rb").read()
    print("=" * 70)
    print(f"[{name}] size={len(data)} bytes  entropy={entropy(data):.3f}/8.000")

    # --- trailing data after last EOI ---
    last_eoi = data.rfind(b"\xff\xd9")
    trail = data[last_eoi + 2:] if last_eoi >= 0 else b""
    print(f"  last EOI @ {last_eoi}, trailing bytes = {len(trail)}")

    # --- SOI / EOI counts ---
    # Python 3.9~3.11 的 f-string 表达式里不允许反斜杠，先算成变量（3.12 才放宽）
    soi_n = data.count(b"\xff\xd8\xff")
    eoi_n = data.count(b"\xff\xd9")
    print(f"  SOI(FFD8FF) count = {soi_n}   EOI(FFD9) count = {eoi_n}")

    # --- segment walk from start ---
    p = 0
    print("  segments:")
    while p < len(data) - 1:
        if data[p] != 0xFF:
            break
        m = data[p + 1]
        if m in (0xD8, 0xD9) or 0xD0 <= m <= 0xD7 or m == 0x01:
            print(f"    0x{p:06x} FF{m:02X} {MARKERS.get(m,'?')}")
            p += 2
            if m == 0xD9:
                break
            continue
        if m == 0xDA:  # SOS -> stop walking (entropy data follows)
            ln = struct.unpack(">H", data[p + 2:p + 4])[0]
            print(f"    0x{p:06x} FFDA SOS len={ln}  (entropy-coded data follows)")
            break
        ln = struct.unpack(">H", data[p + 2:p + 4])[0]
        seg = data[p + 4:p + 2 + ln]
        tag = MARKERS.get(m, "?")
        extra = ""
        if m in (0xFE, 0xE1, 0xED):  # comment / EXIF / IPTC
            extra = "  HEX=" + seg[:48].hex() + ("..." if len(seg) > 48 else "")
        print(f"    0x{p:06x} FF{m:02X} {tag} len={ln} payload={len(seg)}{extra}")
        p += 2 + ln

    # --- signature scan across whole file ---
    hits = []
    for sig, label in SIGS.items():
        start = 0
        while True:
            idx = data.find(sig, start)
            if idx < 0:
                break
            hits.append((idx, label))
            start = idx + 1
    hits.sort()
    print(f"  signatures found ({len(hits)}):")
    for off, label in hits[:40]:
        print(f"    0x{off:06x}  {label}")

    # --- strings ---
    runs = ascii_runs(data, 5)
    flagish = [r for r in runs if re.search(r"flag|ctf|key|pass|secret|http|\.com|\.cn", r, re.I)]
    print(f"  ascii strings >=5: {len(runs)}  (suspicious {len(flagish)})")
    for r in flagish[:20]:
        print("     *", r[:120])
    u16 = utf16_runs(data)
    if u16:
        print(f"  utf16le strings >=4: {len(u16)}")
        for off, s in u16[:10]:
            print(f"     off={off} * {s[:80]}")
    else:
        print("  utf16le strings: none")

    # --- entropy-coded scan region size ---
    if last_eoi > 0 and p > 0 and p < last_eoi:
        scan = data[p:last_eoi]
        print(f"  scan-data bytes ~ {len(scan)}  entropy={entropy(scan):.3f}/8.000")
print("=" * 70)
print("DONE")
