#!/usr/bin/env python3
# pcap_analyze.py - pcap 包分析 (纯 stdlib, 不依赖 scapy)
# 解析 libpcap: global header -> packet records -> Ethernet/IPv4/TCP/UDP
# 提取每个流的载荷, 搜 flag / 字符串, 命中即由 crypto_common 风格 report_and_exit 退出。
# 用法: python pcap_analyze.py <file.pcap> [--strings] [--no-exit]
import argparse
import os
import re
import sys
import struct

try:
    import crypto_common as C
except ImportError:
    # 允许单独运行: 回退到 ctf_crypto 目录
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "ctf_crypto"))
    import crypto_common as C

_MAGICS = {0xA1B2C3D4: ">", 0xD4C3B2A1: "<", 0xA1B23C4D: ">"}


def _ipv4(addr):
    return ".".join(str(b) for b in addr)


def parse(pcap, stop_on_flag=True):
    if len(pcap) < 24:
        return []
    magic = struct.unpack(">I", pcap[:4])[0]
    if magic not in _MAGICS:
        print("[x] 不是标准 pcap (magic 不匹配)")
        return []
    end = _MAGICS[magic]
    nano = (magic == 0xA1B23C4D)
    (ver_maj, ver_min, _tz, _sig, snaplen, network) = struct.unpack(
        end + "HHIIII", pcap[4:24])
    print(f"[*] pcap: linktype={network} snaplen={snaplen} endian={'>' if end=='>' else '<'}")

    streams = {}  # key -> list of payload bytes
    offset = 24
    flags_found = []
    while offset + 16 <= len(pcap):
        ts_sec, ts_usec, incl, orig = struct.unpack(end + "IIII", pcap[offset:offset + 16])
        offset += 16
        pkt = pcap[offset:offset + incl]
        offset += incl
        if len(pkt) < incl:
            break
        payload = _parse_packet(pkt, network)
        if payload is None:
            continue
        proto, sport, dport, src, dst, data = payload
        key = (proto, min(src, dst) + ":" + max(src, dst), min(sport, dport), max(sport, dport)) \
            if proto == "TCP" else (proto, src, dst, sport, dport)
        streams.setdefault(key, []).append(data)
        if data:
            fl = C.find_flags(data)
            if fl:
                flags_found.append((key, fl))
                if stop_on_flag:
                    C.report_and_exit(fl, "pcap:" + _key_str(key))

    return streams, flags_found


def _key_str(key):
    if key[0] == "TCP":
        _, hosts, sp, dp = key
        return f"TCP {hosts} {sp}->{dp}"
    return str(key)


def _parse_packet(pkt, network):
    i = 0
    if network == 1:  # Ethernet
        if len(pkt) < 14:
            return None
        ethertype = struct.unpack(">H", pkt[12:14])[0]
        i = 14
        if ethertype == 0x8100:  # VLAN tag
            if len(pkt) < 18:
                return None
            ethertype = struct.unpack(">H", pkt[16:18])[0]
            i = 18
        if ethertype != 0x0800:
            return None  # 仅处理 IPv4
    elif network == 101:  # RAW IP
        i = 0
    elif network == 113:  # Linux cooked capture
        if len(pkt) < 16:
            return None
        i = 16
    else:
        return None

    if len(pkt) < i + 20:
        return None
    ver_ihl = pkt[i]
    ihl = (ver_ihl & 0x0F) * 4
    if ver_ihl >> 4 != 4 or ihl < 20:
        return None
    total_len = struct.unpack(">H", pkt[i + 2:i + 4])[0]
    proto = pkt[i + 9]
    src = _ipv4(pkt[i + 12:i + 16])
    dst = _ipv4(pkt[i + 16:i + 20])
    ip_end = i + total_len if total_len > 0 else len(pkt)
    p = i + ihl
    if proto == 6:  # TCP
        if p + 20 > ip_end:
            return None
        sport, dport = struct.unpack(">HH", pkt[p:p + 4])
        data_off = (pkt[p + 12] >> 4) * 4
        data = pkt[p + data_off:ip_end]
        return ("TCP", sport, dport, src, dst, data)
    elif proto == 17:  # UDP
        if p + 8 > ip_end:
            return None
        sport, dport = struct.unpack(">HH", pkt[p:p + 4])
        length = struct.unpack(">H", pkt[p + 4:p + 6])[0]
        data = pkt[p + 8:p + 8 + (length - 8 if length >= 8 else 0)]
        return ("UDP", sport, dport, src, dst, data)
    return None


def strings(data, minlen=4):
    return [m.group(0) for m in re.finditer(rb"[ -~]{%d,}" % minlen, data)]


def main():
    ap = argparse.ArgumentParser(description="pcap 包分析 (纯 stdlib)")
    ap.add_argument("pcap")
    ap.add_argument("--strings", action="store_true", help="额外 dump 可读字符串")
    ap.add_argument("--no-exit", action="store_true", help="命中 flag 不退出, 仅列出")
    ap.add_argument("--max-strings", type=int, default=200)
    args = ap.parse_args()
    print(C.BANNER)
    with open(args.pcap, "rb") as f:
        data = f.read()
    streams, flags = parse(data, stop_on_flag=not args.no_exit)
    if not streams:
        print("[~] 无可用流。")
        return 1
    print(f"[*] 解析出 {len(streams)} 个传输流:")
    for key, payloads in streams.items():
        total = sum(len(p) for p in payloads)
        print(f"    {_key_str(key)}  载荷 {len(payloads)} 段 / {total} 字节")
        if args.strings:
            seen = 0
            for p in payloads:
                for s in strings(p):
                    print(f"        {s[:120]!r}")
                    seen += 1
                    if seen >= args.max_strings:
                        break
                if seen >= args.max_strings:
                    break
    if flags:
        print(f"\n[✓] 命中 {len(flags)} 处 flag:")
        for key, fl in flags:
            for f in fl:
                print(f"    >>> [{_key_str(key)}] {f.decode('utf-8','replace')}")
        return 0
    print("\n[~] 未在载荷中发现 flag。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
