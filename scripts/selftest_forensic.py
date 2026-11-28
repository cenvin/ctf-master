#!/usr/bin/env python3
# ctf_forensic 离线自测: 不依赖外网/真实样本, 验证 carve / pcap / pdf 三件套可跑且 flag 命中即退出。
import os
import re
import sys
import zlib
import struct
import tempfile
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

fails = []


def check(name, ok, detail=""):
    mark = "[PASS]" if ok else "[FAIL]"
    print(f"{mark} {name}" + (f"  -> {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def write(path, data):
    with open(path, "wb") as f:
        f.write(data)


# ---- 1. carve: PNG + ZIP 签名块 ----
def make_carve_blob():
    png = (b"\x89PNG\r\n\x1a\n" + os.urandom(50) + b"IEND\xaeB`\x82")
    zipf = (b"PK\x03\x04" + os.urandom(30) + b"PK\x05\x06")
    return b"junkjunk" + png + b"midstuff" + zipf + b"tail"


# ---- 2. pcap: 合成 Ethernet/IPv4/TCP + flag 载荷 ----
def make_pcap():
    magic = 0xA1B2C3D4  # big endian
    ghdr = struct.pack(">IHHIIII", magic, 2, 4, 0, 0, 65535, 1)
    payload = b"GET /admin?token=flag{synthetic_pcap_test} HTTP/1.1"
    eth = b"\x00" * 12 + b"\x08\x00"
    total = 20 + 20 + len(payload)
    ipv4 = struct.pack(">BBHHHBBH4s4s", 0x45, 0, total, 0, 0, 64, 6, 0,
                       b"\x0a\x00\x00\x01", b"\x0a\x00\x00\x02")
    tcp = struct.pack(">HHIIHHHH", 1234, 80, 1, 0, 0x5000, 0xFAF0, 0, 0)
    pkt = eth + ipv4 + tcp + payload
    rec = struct.pack(">IIII", 0, 0, len(pkt), len(pkt)) + pkt
    return ghdr + rec


# ---- 3. pdf: 含 flag 的流 + 原文 ----
def make_pdf():
    stream_body = zlib.compress(b"secret-in-stream flag{stream_pdf_test}")
    head = b"%PDF-1.4\n1 0 obj<</Type/Catalog>>endobj\n"
    obj2 = b"2 0 obj<</Length %d>>stream\n" % len(stream_body)
    pdf = head + obj2 + stream_body + \
        b"\nendstream endobj\nflag{raw_pdf_test}\n%%EOF\n"
    return pdf


def run_tool(script, *cli, input_bytes=None):
    p = subprocess.run([PY, os.path.join(HERE, script), *cli],
                       capture_output=True)
    return p.returncode, p.stdout + p.stderr


def main():
    tmp = tempfile.mkdtemp(prefix="ctf_forensic_test_")
    print(f"[*] 自测临时目录: {tmp}\n")

    # --- carve ---
    blob = make_carve_blob()
    blob_path = os.path.join(tmp, "dump.bin")
    write(blob_path, blob)
    outdir = os.path.join(tmp, "carved")
    rc, out = run_tool("carve.py", blob_path, "-o", outdir)
    carved_files = []
    if os.path.isdir(outdir):
        carved_files = os.listdir(outdir)
    check("carve: 退出码0", rc == 0, f"rc={rc}")
    check("carve: 切出 png 片段", any("png" in f for f in carved_files),
          f"files={carved_files}")
    check("carve: 切出 zip 片段", any("zip" in f for f in carved_files),
          f"files={carved_files}")

    # --- pcap (命中即退出) ---
    pcap_path = os.path.join(tmp, "cap.pcap")
    write(pcap_path, make_pcap())
    rc, out = run_tool("pcap_analyze.py", pcap_path)
    check("pcap: 命中 flag 立即退出(rc=0)", rc == 0, f"rc={rc}")
    check("pcap: 输出含 >>> flag", b">>> flag{synthetic_pcap_test}" in out,
          out.decode("utf-8", "replace")[-200:])

    # --- pcap (--no-exit 仍能列出) ---
    rc, out = run_tool("pcap_analyze.py", pcap_path, "--no-exit")
    check("pcap: --no-exit 列出 flag (rc=0)", rc == 0 and
          b"flag{synthetic_pcap_test}" in out, f"rc={rc}")

    # --- pdf (命中即退出, 优先 stream) ---
    pdf_path = os.path.join(tmp, "doc.pdf")
    write(pdf_path, make_pdf())
    rc, out = run_tool("pdf_analyze.py", pdf_path)
    check("pdf: 命中 flag 立即退出(rc=0)", rc == 0, f"rc={rc}")
    check("pdf: 输出含 >>> flag", b">>> flag" in out,
          out.decode("utf-8", "replace")[-200:])

    # --- pdf 原文 flag (去掉流也能命中) ---
    pdf2 = b"%PDF-1.4\nflag{raw_only_pdf_test}\n%%EOF\n"
    pdf2_path = os.path.join(tmp, "doc2.pdf")
    write(pdf2_path, pdf2)
    rc, out = run_tool("pdf_analyze.py", pdf2_path)
    check("pdf: 原文 flag 命中", rc == 0 and
          b"flag{raw_only_pdf_test}" in out, f"rc={rc}")

    print()
    if fails:
        print(f"[x] 失败 {len(fails)} 项: {fails}")
        sys.exit(1)
    print("[✓] ctf_forensic 全部自测通过")


if __name__ == "__main__":
    main()
