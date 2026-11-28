#!/usr/bin/env python3
# _jpeg_seg.py - 枚举 JPEG 段, dump COM/APPn 里的可读内容
import re
import struct
import sys

if len(sys.argv) < 2:
    print("用法: python _jpeg_seg.py <file.jpg> [file2.jpg ...]")
    print("      枚举 JPEG 段, dump COM/APPn 里的可读内容")
    raise SystemExit(2)

FILES = sys.argv[1:]
MARK = {
    0xD8: "SOI", 0xD9: "EOI", 0xDA: "SOS", 0xC4: "DHT", 0xDB: "DQT",
    0xDD: "DRI", 0xFE: "COM", 0xC0: "SOF0", 0xC1: "SOF1", 0xC2: "SOF2",
    0xC3: "SOF3", 0xE0: "APP0", 0xE1: "APP1", 0xE2: "APP2", 0xE3: "APP3",
    0xE4: "APP4", 0xE5: "APP5", 0xE6: "APP6", 0xE7: "APP7", 0xE8: "APP8",
    0xE9: "APP9", 0xEA: "APP10", 0xEB: "APP11", 0xEC: "APP12", 0xED: "APP13",
    0xEE: "APP14", 0xEF: "APP15",
}

def printable(b):
    return re.findall(rb"[\x20-\x7e]{4,}", b)

for f in FILES:
    data = open(f, "rb").read()
    print("=" * 70)
    print(f)
    i = 0
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        mk = data[i + 1]
        if mk == 0xFF:
            i += 1
            continue
        name = MARK.get(mk, f"0x{mk:02X}")
        if mk in (0xD8, 0xD9) or 0xD0 <= mk <= 0xD7:
            print(f"  @{i:6d} FF{mk:02X} {name}")
            i += 2
            if mk == 0xD9:
                break
            continue
        if mk == 0xDA:  # SOS -> entropy data follows
            seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
            print(f"  @{i:6d} FFDA SOS (len={seglen}) -> entropy-coded data begins")
            break
        seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
        payload = data[i + 4:i + 2 + seglen]
        extra = ""
        if mk == 0xFE or 0xE0 <= mk <= 0xEF:
            ps = printable(payload)
            if ps:
                extra = " | " + " / ".join(p.decode("latin1") for p in ps[:6])[:200]
        print(f"  @{i:6d} FF{mk:02X} {name} len={seglen}{extra}")
        i += 2 + seglen
