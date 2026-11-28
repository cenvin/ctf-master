#!/usr/bin/env python3
"""
web_obf_decode.py —— 还原 obfuscator.io 风格的 JS 字符串混淆。

典型形态（CTF Web 前端题常见）：
    var _0x3dd2 = ['ZUXDiiA=', 'e8KafsKX...'];
    var _0x2c19 = function(_0x3dd25c, _0x2c1976) { ...RC4... };
    ... alert(_0x2c19('0x1','GK)i'));

混淆链：base64 -> atob -> decodeURIComponent(UTF-8) -> RC4(密钥=调用点第二个参数) -> 明文
关键点：解码器按「索引」缓存结果，每个索引必须用它在源码里对应的密钥**首次**调用，
        若先用别的密钥调过该索引，之后永远返回乱码。

用法：
    # 单串解密
    python web_obf_decode.py --b64 "ZUXDiiA=" --key "fhy)"

    # 直接从 JS 文件自动提取字符串表 + 调用点并全部还原
    python web_obf_decode.py --js Player.js

    # 显式列出候选密钥，逐个尝试（不确定密钥时用）
    python web_obf_decode.py --b64 "<串>" --brute "fhy)" "GK)i" "dhCd"
"""
import argparse
import base64
import re
import sys


def rc4_decrypt(data: str, key: str) -> str:
    """obfuscator.io 的 RC4 变体：密钥按 charCodeAt 逐字符取值，明文按 charCodeAt 异或。"""
    if not key:
        raise ValueError("密钥不能为空")
    s = list(range(256))
    codes = [ord(c) for c in key]
    j = 0
    for i in range(256):
        j = (j + s[i] + codes[i % len(codes)]) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    out = []
    for ch in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        k = s[(s[i] + s[j]) % 256]
        out.append(chr(ord(ch) ^ k))
    return "".join(out)


def obf_decode(b64: str, key: str) -> str:
    try:
        raw = base64.b64decode(b64 + "=" * (-len(b64) % 4)).decode("utf-8")
    except Exception as e:
        raise ValueError(f"base64/UTF-8 解码失败: {e}")
    return rc4_decrypt(raw, key)


def is_printable(text: str, threshold: float = 0.9) -> bool:
    if not text:
        return False
    good = sum(1 for c in text if c.isprintable() or c in "\r\n\t")
    return good / len(text) >= threshold


def auto_from_js(path: str):
    """从 JS 中自动提取字符串表、解码函数名与其对应的表、以及调用点。"""
    js = open(path, encoding="utf-8", errors="replace").read()

    # 字符串表：var _0x3dd2=['a','b',...]
    tables = {}
    for m in re.finditer(r"var\s+(_0x[0-9a-zA-Z]+)\s*=\s*\[(.*?)\]\s*;", js, re.S):
        items = re.findall(r"'([^']*)'|\"([^\"]*)\"", m.group(2))
        vals = [a or b for a, b in items]
        if vals:
            tables[m.group(1)] = vals

    # 解码函数 -> 它引用的字符串表名（函数体开头形如 var x=_0x3dd2[idx]）
    fn_table = {}
    for m in re.finditer(
        r"var\s+(_0x[0-9a-zA-Z]+)\s*=\s*function\s*\([^)]*\)\s*\{(.{0,600})", js, re.S
    ):
        ref = re.search(r"(_0x[0-9a-zA-Z]+)\s*\[", m.group(2))
        if ref and ref.group(1) in tables:
            fn_table[m.group(1)] = ref.group(1)

    # 调用点：_0x2c19('0x0','fhy)')
    calls = re.findall(
        r"(_0x[0-9a-zA-Z]+)\(\s*'(0x[0-9a-fA-F]+)'\s*,\s*'([^']*)'\s*\)", js
    )
    # 每个 (函数, 索引) 只取源码里第一次出现的密钥，避免缓存污染
    seen = set()
    results = []
    for fn, idx, key in calls:
        if (fn, idx) in seen or fn not in fn_table:
            continue
        seen.add((fn, idx))
        try:
            n = int(idx, 16)
            tbl = tables[fn_table[fn]]
            plain = obf_decode(tbl[n], key)
            results.append((fn, idx, key, plain, is_printable(plain)))
        except Exception as e:
            results.append((fn, idx, key, f"[ERR] {e}", False))
    return results


def main():
    ap = argparse.ArgumentParser(description="还原 obfuscator.io JS 字符串混淆")
    ap.add_argument("--js", help="JS 文件路径，自动提取并解密全部调用点")
    ap.add_argument("--b64", help="单个混淆字符串（base64）")
    ap.add_argument("--key", help="RC4 密钥")
    ap.add_argument("--brute", nargs="+", help="候选密钥列表，输出可读结果")
    args = ap.parse_args()

    if args.js:
        rows = auto_from_js(args.js)
        if not rows:
            print("未找到可识别的字符串表/调用点", file=sys.stderr)
            return 1
        for fn, idx, key, plain, ok in rows:
            mark = "OK " if ok else "?? "
            print(f"[{mark}] {fn}({idx}, {key!r}) => {plain!r}")
        return 0

    if not args.b64:
        ap.print_help()
        return 1

    if args.brute:
        for k in args.brute:
            try:
                p = obf_decode(args.b64, k)
                if is_printable(p):
                    print(f"[OK ] key={k!r} => {p!r}")
            except Exception:
                pass
        return 0

    if not args.key:
        print("需要 --key 或 --brute", file=sys.stderr)
        return 1
    print(obf_decode(args.b64, args.key))
    return 0


if __name__ == "__main__":
    sys.exit(main())
