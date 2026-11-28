#!/usr/bin/env python3
# run_crypto.py - CTF crypto 一键编排: 编码链解码 + 古典密码 + RSA + 哈希识别
# 用法:
#   python run_crypto.py <file|string>           自动判定并跑编码/古典
#   python run_crypto.py --rsa challenge.json    跑 RSA 攻击
#   python run_crypto.py --hash HASHSTRING       仅做哈希识别
# 命中 flag 立即打印 >>> flag 并退出 (统一 report_and_exit)。
import argparse
import json
import os
import sys

import crypto_common as C
import encoding
import classical
import rsa_attacks
import hashid


def looks_like_hash(s):
    s = s.strip()
    if len(s) in (8, 16, 32, 40, 56, 64, 96, 128) and all(c in "0123456789abcdefABCDEF" for c in s):
        return True
    if s.startswith("$") or s.startswith("*"):
        return True
    return False


def run_blob(data):
    """对一串密文/编码, 先编码链后古典, 命中即退出。"""
    text = C.to_text(data)
    # 1) 编码链自动解码 (含 flag 搜索 + 退出)
    try:
        encoding.run(data, stop_on_flag=True)
    except SystemExit:
        raise  # 命中 flag 已退出
    # 2) 古典密码 (仅当像字母密文, 且含足够字母)
    letters = sum(1 for c in text if c.isalpha())
    if letters >= 12:
        try:
            classical.run(text, stop_on_flag=True)
        except SystemExit:
            raise
    print("[x] 编码链 + 古典密码均未自动解出 flag。")


def main():
    ap = argparse.ArgumentParser(description="CTF crypto 一键编排")
    ap.add_argument("input", nargs="?", help="文件或字符串")
    ap.add_argument("--rsa", help="RSA challenge.json")
    ap.add_argument("--hash", help="哈希字符串, 仅做识别")
    ap.add_argument("--stdin", action="store_true", help="从 stdin 读输入")
    args = ap.parse_args()
    print(C.BANNER)

    if args.hash:
        hashid.run(args.hash)
        return 0
    if args.rsa:
        with open(args.rsa, encoding="utf-8") as f:
            ch = json.load(f)
        name, m = rsa_attacks.solve(ch)
        if name is None or m is None:
            print("[x] RSA 内置攻击均未解出。")
            return 1
        mb = rsa_attacks.int_to_bytes(m)
        print(f"[✓] 攻击成功: {name}")
        print(f"    m = {m}")
        flags = C.find_flags(mb)
        if flags:
            C.report_and_exit(flags, name)
        print(f"    bytes = {mb!r}")
        return 0

    # 读输入
    if args.stdin:
        data = sys.stdin.buffer.read()
    elif args.input:
        if os.path.isfile(args.input):
            with open(args.input, "rb") as f:
                data = f.read()
        else:
            data = args.input.encode("utf-8", "replace")
    else:
        ap.error("需提供 input 或一个 --flag")
        return 1

    # 若整体像哈希, 顺带识别一下 (不阻断)
    try:
        s = data.decode("utf-8").strip()
        if looks_like_hash(s):
            print("[*] 输入疑似哈希, 先识别:")
            hashid.run(s)
    except Exception:
        pass

    run_blob(data)
    return 1


if __name__ == "__main__":
    sys.exit(main())
