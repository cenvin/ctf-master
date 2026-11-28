#!/usr/bin/env python3
"""TLS 1.0/1.2 RSA 密钥交换流量解密（无需 tshark / Wireshark）。

支持两种场景：
  1) 完整握手：ClientKeyExchange 里的 premaster 用服务器 RSA 私钥解开；
  2) 会话复用（Session Resumption）：连接无 CKE，但 ServerHello 的 session_id
     与前面已解出的完整握手一致 —— 复用同一 master secret，配合本连接的
     client/server random 重新派生 key_block 即可解密。

用法:
  python3 tls_rsa_decrypt.py cap.pcap --key ssc.key --ip 52.214.142.175 --port 443
  python3 tls_rsa_decrypt.py cap.pcap --key ssc.key --dump        # 打印全部明文
"""
import argparse, struct, hashlib, hmac, sys
from collections import defaultdict

from scapy.all import rdpcap, TCP, IP, Raw
from cryptography.hazmat.primitives.serialization import load_pem_private_key
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SUITES = {
    0x000A: ("3DES", 24, 20, 8),
    0x002F: ("AES128", 16, 20, 16),
    0x0035: ("AES256", 32, 20, 16),
    0x003C: ("AES128", 16, 32, 16),
    0x003D: ("AES256", 32, 32, 16),
}

def p_hash(hashmod, secret, seed, n):
    out, a = b"", seed
    while len(out) < n:
        a = hmac.new(secret, a, hashmod).digest()
        out += hmac.new(secret, a + seed, hashmod).digest()
    return out[:n]

def prf(version, secret, label, seed, n):
    ls = label.encode() + seed
    if version >= 0x0303:
        return p_hash(hashlib.sha256, secret, ls, n)
    half = (len(secret) + 1) // 2
    return bytes(a ^ b for a, b in zip(p_hash(hashlib.md5, secret[:half], ls, n),
                                       p_hash(hashlib.sha1, secret[len(secret)-half:], ls, n)))

def reasm(segs):
    uniq = {}
    for s, d in segs:
        if s not in uniq or len(d) > len(uniq[s]):
            uniq[s] = d
    out, cur = bytearray(), None
    for s in sorted(uniq):
        d = uniq[s]
        if cur is None:
            out += d; cur = s + len(d); continue
        e = s + len(d)
        if e <= cur:
            continue
        if s > cur:
            out += b"\x00" * (s - cur); out += d; cur = e
        else:
            out += d[cur-s:]; cur = e
    return bytes(out)

def records(data):
    out, i = [], 0
    while i + 5 <= len(data):
        ln = struct.unpack(">H", data[i+3:i+5])[0]
        if i + 5 + ln > len(data):
            break
        out.append((data[i], data[i+1:i+3], data[i+5:i+5+ln]))
        i += 5 + ln
    return out

def handshakes(recs):
    for typ, ver, body in recs:
        if typ != 22:
            continue
        i = 0
        while i + 4 <= len(body):
            hs = body[i]
            hl = int.from_bytes(body[i+1:i+4], "big")
            if i + 4 + hl > len(body):
                break
            yield hs, body[i+4:i+4+hl]
            i += 4 + hl

def decrypt_records(data, name, key_b, iv):
    plain = b""
    prev = iv
    for typ, ver, body in records(data):
        if typ != 23 or not body:
            continue
        if name == "3DES":
            iv_use, enc = prev, body
        else:
            iv_use, enc = body[:16], body[16:]
        d = Cipher(algorithms.TripleDES(key_b) if name == "3DES" else algorithms.AES(key_b),
                   modes.CBC(iv_use)).decryptor()
        out = d.update(enc) + d.finalize()
        if name == "3DES" and len(enc) >= 8:
            prev = enc[-8:]
        if not out:
            continue
        pad = out[-1]
        if 1 <= pad <= 16 and out.endswith(bytes([pad]) * pad):
            out = out[:-pad]
        plain += out
    return plain

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pcap")
    ap.add_argument("--key", required=True)
    ap.add_argument("--ip")
    ap.add_argument("--port", type=int, default=443)
    ap.add_argument("--dump", action="store_true")
    a = ap.parse_args()

    priv = load_pem_private_key(open(a.key, "rb").read(), password=None)

    c2s, s2c = defaultdict(list), defaultdict(list)
    for p in rdpcap(a.pcap):
        if not (p.haslayer(TCP) and p.haslayer(Raw) and p.haslayer(IP)):
            continue
        ip, tcp, d = p[IP], p[TCP], bytes(p[Raw].load)
        if a.ip:
            if ip.dst == a.ip and tcp.dport == a.port:
                c2s[tcp.sport].append((tcp.seq, d))
            elif ip.src == a.ip and tcp.sport == a.port:
                s2c[tcp.dport].append((tcp.seq, d))
        else:
            if tcp.dport == a.port:
                c2s[tcp.sport].append((tcp.seq, d))
            elif tcp.sport == a.port:
                s2c[tcp.dport].append((tcp.seq, d))

    sessions, conns = {}, {}

    for port in sorted(c2s):
        cd, sd = reasm(c2s[port]), reasm(s2c[port])
        rc, rs = records(cd), records(sd)
        cr = enc = sr = sid = cipher = None
        for hs, msg in handshakes(rc):
            if hs == 1 and len(msg) >= 34:
                cr = msg[2:34]
            elif hs == 16 and len(msg) >= 2:
                enc = msg[2:2+struct.unpack(">H", msg[:2])[0]]
        for hs, msg in handshakes(rs):
            if hs == 2 and len(msg) >= 38:
                sr = msg[2:34]
                sl = msg[34]
                sid = msg[35:35+sl]
                cipher = struct.unpack(">H", msg[35+sl:37+sl])[0]
        conns[port] = dict(cd=cd, sd=sd, cr=cr, sr=sr, sid=sid, cipher=cipher)
        if cr and sr and cipher in SUITES and enc:
            try:
                pre = priv.decrypt(enc, padding.PKCS1v15())
            except Exception:
                continue
            master = prf(0x0301, pre, "master secret", cr + sr, 48)
            sessions[sid] = (master, cipher)
            conns[port]["master"] = master

    for port, c in conns.items():
        if "master" not in c and c["sid"] in sessions:
            c["master"] = sessions[c["sid"]][0]
            c["cipher"] = sessions[c["sid"]][1]

    for port in sorted(conns):
        c = conns[port]
        if not c.get("master") or c["cipher"] not in SUITES:
            continue
        name, klen, mlen, ivlen = SUITES[c["cipher"]]
        kb = prf(0x0301, c["master"], "key expansion", c["sr"] + c["cr"], 2*(mlen + klen + ivlen))
        o = 0
        c_mac, s_mac = kb[o:o+mlen], kb[o+mlen:o+2*mlen]; o += 2*mlen
        c_key, s_key = kb[o:o+klen], kb[o+klen:o+2*klen]; o += 2*klen
        c_iv, s_iv = kb[o:o+ivlen], kb[o+ivlen:o+2*ivlen]

        for direction, data, kb_, iv in (("C->S", c["cd"], c_key, c_iv), ("S->C", c["sd"], s_key, s_iv)):
            plain = decrypt_records(data, name, kb_, iv)
            if not plain:
                continue
            start = plain.find(b"HTTP/")
            body = plain[start:] if start >= 0 else plain
            print(f"\n===== port={port} {direction} cipher=0x{c['cipher']:04x} {name} {len(plain)}B =====")
            print(body[:200000 if a.dump else 3000].decode("utf-8", "replace"))

if __name__ == "__main__":
    main()
