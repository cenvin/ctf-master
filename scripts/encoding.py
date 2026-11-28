#!/usr/bin/env python3
# encoding.py - 编码链自动解码 (纯 stdlib)
# 给一段乱码, 自动尝试 base64/32/85/hex/rot13/url/reverse 的任意组合链式解码, 直到出 flag。
# 配合 crypto_common.find_flags 命中即由 run_crypto 统一退出。
import base64
import binascii
import re
import urllib.parse
import codecs
import crypto_common as C

# 允许的变换 (输入/输出均为 bytes)
def _is_b64(d):
    if len(d) < 4 or len(d) % 4 != 0:
        return False
    return bool(re.fullmatch(rb"[A-Za-z0-9+/=]+", d))


def t_b64(d):
    if not _is_b64(d):
        return None
    try:
        return base64.b64decode(d, validate=True)
    except Exception:
        return None


def t_b64u(d):
    if len(d) < 4 or len(d) % 4 != 0:
        return None
    return base64.urlsafe_b64decode(d + b"=" * (-len(d) % 4)) if re.fullmatch(rb"[A-Za-z0-9=_-]+", d) else None


def t_b32(d):
    if len(d) < 8 or len(d) % 8 != 0:
        return None
    if not re.fullmatch(rb"[A-Z2-7=]+", d):
        return None
    try:
        return base64.b32decode(d)
    except Exception:
        return None


def t_b85(d):
    if not re.fullmatch(rb"[!-r-u~-]+", d):
        return None
    try:
        return base64.b85decode(d)
    except Exception:
        return None


def t_hex(d):
    s = d.strip()
    if len(s) < 2 or len(s) % 2 != 0:
        return None
    if not re.fullmatch(rb"[0-9a-fA-F]+", s):
        return None
    try:
        return binascii.unhexlify(s)
    except Exception:
        return None


def t_ascii85(d):
    try:
        return base64.a85decode(d)
    except Exception:
        return None


def t_rot13(d):
    try:
        return codecs.decode(d.decode("ascii"), "rot_13").encode("ascii")
    except Exception:
        return None


def t_reverse(d):
    return d[::-1]


def t_url(d):
    try:
        s = d.decode("ascii")
    except Exception:
        return None
    u = urllib.parse.unquote(s)
    return u.encode("utf-8", "replace") if u != s else None


TRANSFORMS = [
    ("b64", t_b64), ("b64url", t_b64u), ("b32", t_b32), ("b85", t_b85),
    ("ascii85", t_ascii85), ("hex", t_hex), ("rot13", t_rot13),
    ("reverse", t_reverse), ("url", t_url),
]


def _printable_ratio(d):
    if not d:
        return 0.0
    ok = sum(1 for b in d if 9 <= b <= 13 or 32 <= b <= 126 or b >= 128)
    return ok / len(d)


def decode_chain(start, max_depth=10, max_states=4000, stop_on_flag=True):
    """BFS 遍历编码组合, 命中 flag 立即退出; 返回 (found_flags, best_candidates)。"""
    seen = set()
    queue = [(start, 0, [])]
    seen.add(start)
    visited = 0
    best = []  # (score, text, path)
    while queue and visited < max_states:
        data, depth, path = queue.pop(0)
        visited += 1
        flags = C.find_flags(data)
        if flags:
            if stop_on_flag:
                C.report_and_exit(flags, "encoding:" + ">".join(path))
            return flags, []
        if depth >= max_depth:
            continue
        for name, fn in TRANSFORMS:
            try:
                out = fn(data)
            except Exception:
                out = None
            if out is None or out == data or len(out) == 0:
                continue
            # 启发式剪枝: 输出过于随机且很短才保留 (可能是中间二进制)
            if out not in seen and (_printable_ratio(out) > 0.6 or depth < 3):
                seen.add(out)
                queue.append((out, depth + 1, path + [name]))
                if _printable_ratio(out) > 0.85 and len(out) < 200:
                    best.append((0 - len(out), out, path + [name]))
    best.sort(key=lambda x: x[0])
    return [], [b for _, b, _ in best[:8]]


def run(data, max_depth=10, stop_on_flag=True):
    print(f"[*] 编码链自动解码: 输入长度 {len(data)} (max_depth={max_depth})")
    flags, cands = decode_chain(data, max_depth, stop_on_flag=stop_on_flag)
    if not flags:
        print("[~] 未自动解码出 flag, 列出评分最高的几个候选:")
        for c in cands[:5]:
            snippet = c[:120]
            print(f"    {snippet!r}")
    return 0


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("usage: python encoding.py <file|string>")
        sys.exit(1)
    arg = sys.argv[1]
    try:
        data = open(arg, "rb").read()
    except Exception:
        data = arg.encode("utf-8", "replace")
    run(data)
