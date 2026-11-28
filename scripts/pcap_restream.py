#!/usr/bin/env python3
"""通用 pcap/pcapng TCP 流重组：按四元组+seq 排序拼接 payload。
用法：
  python3 pcap_restream.py <file> --list          列出所有流及方向/字节数
  python3 pcap_restream.py <file> --flow 0 --out x.bin   导出第 N 条流
  python3 pcap_restream.py <file> --search 'form-data'   列出含关键字的流
"""
import sys, argparse
from collections import defaultdict
from scapy.all import rdpcap, TCP, IP, IPv6, Raw

def load(path):
    return rdpcap(path)

def group(pkts):
    flows = defaultdict(list)   # key -> [(seq, payload)]
    order = []
    for p in pkts:
        if not p.haslayer(TCP) or not p.haslayer(Raw):
            continue
        ip = p.getlayer(IP) or p.getlayer(IPv6)
        if ip is None:
            continue
        src, dst = ip.src, ip.dst
        key = (src, p[TCP].sport, dst, p[TCP].dport)
        if key not in flows:
            order.append(key)
        flows[key].append((p[TCP].seq, bytes(p[Raw].load)))
    return flows, order

def reassemble(segs):
    """按 seq 拼接，丢弃被完全覆盖的重复段。"""
    segs = sorted(segs, key=lambda x: x[0])
    buf = bytearray()
    cur = None
    for seq, data in segs:
        if cur is None:
            buf += data
            cur = seq + len(data)
            continue
        end = seq + len(data)
        if end <= cur:          # 完全重复
            continue
        if seq > cur:           # 空洞（丢包），补零占位
            buf += b"\x00" * (seq - cur)
            buf += data
            cur = end
        else:                   # 部分重叠
            buf += data[cur - seq:]
            cur = end
    return bytes(buf)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pcap")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--flow", type=int)
    ap.add_argument("--out")
    ap.add_argument("--search")
    a = ap.parse_args()

    pkts = load(a.pcap)
    flows, order = group(pkts)

    if a.list or a.search:
        for i, k in enumerate(order):
            data = reassemble(flows[k])
            tag = ""
            if a.search:
                if a.search.encode() not in data:
                    continue
                tag = " <== MATCH"
            print(f"[{i}] {k[0]}:{k[1]} -> {k[2]}:{k[3]}  {len(data)} bytes{tag}")
            if a.search:
                idx = data.find(a.search.encode())
                print("   ctx:", data[max(0, idx-120):idx+200])
        return

    if a.flow is not None:
        data = reassemble(flows[order[a.flow]])
        if a.out:
            open(a.out, "wb").write(data)
            print(f"wrote {len(data)} bytes -> {a.out}")
        else:
            sys.stdout.buffer.write(data)

if __name__ == "__main__":
    main()
