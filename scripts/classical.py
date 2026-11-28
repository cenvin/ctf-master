#!/usr/bin/env python3
# classical.py - 古典密码自动破译 (纯 stdlib)
# 支持: Caesar / Atbash / Affine / Vigenere(频率分析) / Rail-Fence / Bacon / Playfair(需指定/常见密钥)
# 对每个候选明文搜 flag, 命中即由 crypto_common.report_and_exit 处理 (在 run_crypto 中触发)。
import string
import crypto_common as C

EN_FREQ = {
    'a': 0.0651738, 'b': 0.0124248, 'c': 0.0217339, 'd': 0.0349835,
    'e': 0.1041442, 'f': 0.0197881, 'g': 0.0158610, 'h': 0.0492888,
    'i': 0.0558094, 'j': 0.0009033, 'k': 0.0050529, 'l': 0.0331490,
    'm': 0.0202124, 'n': 0.0564513, 'o': 0.0596302, 'p': 0.0137645,
    'q': 0.0008606, 'r': 0.0497563, 's': 0.0515760, 't': 0.0729357,
    'u': 0.0225134, 'v': 0.0082903, 'w': 0.0171272, 'x': 0.0013692,
    'y': 0.0145984, 'z': 0.0007836,
}


def _clean(s):
    return re.sub(r'[^a-zA-Z]', '', s).lower()


import re


def chi_squared(text):
    letters = _clean(text)
    if not letters:
        return 1e9
    cnt = {c: 0 for c in string.ascii_lowercase}
    for c in letters:
        cnt[c] += 1
    n = len(letters)
    chi = 0.0
    for c in string.ascii_lowercase:
        exp = n * EN_FREQ[c]
        obs = cnt[c]
        if exp > 0:
            chi += (obs - exp) ** 2 / exp
    return chi


def caesar(text, shift):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)


def atbash(text):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((25 - (ord(ch) - base)) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)


def affine(text, a, b):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr(((a * (ord(ch) - base) + b)) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)


AFFINE_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]


def vigenere_decrypt(text, key):
    out = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[ki % len(key)].lower()) - ord('a')
            out.append(chr((ord(ch) - base - shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)


def _best_shift(col):
    best, bestchi = 0, 1e9
    for s in range(26):
        dec = ''.join(chr((ord(c) - ord('a') - s) % 26 + ord('a')) for c in col)
        chi = chi_squared(dec)
        if chi < bestchi:
            bestchi, best = chi, s
    return best


def vigenere_auto(text, maxlen=6):
    letters = _clean(text)
    cands = []
    # 列分解法
    for klen in range(1, maxlen + 1):
        cols = ['' for _ in range(klen)]
        for i, c in enumerate(letters):
            cols[i % klen] += c
        key = ''.join(chr(_best_shift(col) + ord('a')) for col in cols)
        dec = vigenere_decrypt(text, key)
        cands.append((chi_squared(dec), key, dec))
    cands.sort(key=lambda x: x[0])
    return [c for _, c, _ in cands[:3] for _ in [0]] and cands[:3]


def railfence_decrypt(text, rails):
    n = len(text)
    # 计算每一轨长度
    fence = [[None] * n for _ in range(rails)]
    # 标记位置
    pos = []
    r, d = 0, 1
    for i in range(n):
        pos.append(r)
        if r == 0:
            d = 1
        elif r == rails - 1:
            d = -1
        r += d
    # 按轨填回
    idx_by_rail = [[] for _ in range(rails)]
    for i in range(n):
        idx_by_rail[pos[i]].append(i)
    out = [''] * n
    p = 0
    for ri in range(rails):
        for idx in idx_by_rail[ri]:
            out[idx] = text[p]
            p += 1
    return ''.join(out)


def bacon_decrypt(text):
    # 仅取字母, 每 5 个一组 -> 一个字母 (A=00000 style)
    letters = _clean(text)
    mapping = {}
    for i in range(26):
        bits = format(i, '05b').replace('0', 'a').replace('1', 'b')
        mapping[bits] = chr(ord('a') + i)
    out = []
    for i in range(0, len(letters) - 4, 5):
        grp = letters[i:i + 5]
        key = grp.replace('a', 'a').replace('b', 'b').replace('A', 'a').replace('B', 'b')
        if key in mapping:
            out.append(mapping[key])
        else:
            out.append('?')
    return ''.join(out)


def playfair_decrypt(text, key):
    key = _clean(key)
    grid = []
    seen = set()
    for c in key + string.ascii_lowercase:
        if c not in seen:
            seen.add(c)
            grid.append(c)
    # 去 q 常见 variant 这里保留 q
    mat = [grid[i * 5:(i + 1) * 5] for i in range(5)]
    pos = {c: (i, j) for i, row in enumerate(mat) for j, c in enumerate(row)}

    def digraphs(s):
        s = _clean(s)
        s = s.replace('j', 'i')
        out = []
        i = 0
        while i < len(s):
            a = s[i]
            b = s[i + 1] if i + 1 < len(s) else 'x'
            if a == b:
                b = 'x'
                i += 1
            else:
                i += 2
            out.append((a, b))
        return out

    res = []
    for a, b in digraphs(text):
        if a not in pos or b not in pos:
            continue
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            res.append(mat[ra][(ca - 1) % 5] + mat[rb][(cb - 1) % 5])
        elif ca == cb:
            res.append(mat[(ra - 1) % 5][ca] + mat[(rb - 1) % 5][cb])
        else:
            res.append(mat[ra][cb] + mat[rb][ca])
    return ''.join(res)


COMMON_PLAYFAIR_KEYS = ["playfair", "key", "secret", "flag", "ctf"]


def decrypt_all(ciphertext, max_rail=10, max_vig=6):
    """返回 [(方法名, 明文)] 候选列表(按评分排序)。"""
    cands = []  # (score, name, text)

    # Caesar
    for s in range(26):
        t = caesar(ciphertext, s)
        cands.append((chi_squared(t), f"caesar(s={s})", t))
    # Atbash
    t = atbash(ciphertext)
    cands.append((chi_squared(t), "atbash", t))
    # Affine
    for a in AFFINE_A:
        for b in range(26):
            t = affine(ciphertext, a, b)
            cands.append((chi_squared(t), f"affine(a={a},b={b})", t))
    # Vigenere
    for score, key, t in vigenere_auto(ciphertext, max_vig):
        cands.append((score, f"vigenere(key={key})", t))
    # Rail fence
    for r in range(2, max_rail + 1):
        t = railfence_decrypt(ciphertext, r)
        cands.append((chi_squared(t), f"railfence(r={r})", t))
    # Bacon (需恰好 5 倍数字母)
    if len(_clean(ciphertext)) >= 5 and len(_clean(ciphertext)) % 5 == 0:
        t = bacon_decrypt(ciphertext)
        cands.append((chi_squared(t), "bacon", t))
    # Playfair 常见密钥
    for k in COMMON_PLAYFAIR_KEYS:
        try:
            t = playfair_decrypt(ciphertext, k)
            cands.append((chi_squared(t), f"playfair(key={k})", t))
        except Exception:
            pass

    cands.sort(key=lambda x: x[0])
    # 不排除候选: 真实明文可能因 flag 内容(如随机串/xyz) chi 偏高而被截断,
    # 故返回全部, 由 run() 逐条搜 flag (不依赖 chi 排名)。
    return [(name, t) for _, name, t in cands]


def run(ciphertext, max_rail=10, max_vig=6, stop_on_flag=True):
    print(f"[*] 古典密码自动破译: 输入长度 {len(ciphertext)}")
    cands = decrypt_all(ciphertext, max_rail, max_vig)
    flagged = []
    for name, t in cands:
        flags = C.find_flags(t)
        if flags:
            flagged.append((name, t, flags))
    if flagged:
        # 含 flag 形态的候选全部列出, 不依赖 chi 排名 (短明文评分噪声大)
        print(f"[✓] 古典密码命中 {len(flagged)} 个含 flag 形态候选:")
        for name, t, flags in flagged:
            for f in flags:
                try:
                    s = f.decode("utf-8", "replace")
                except Exception:
                    s = repr(f)
                print(f"    >>> [{name}] {s}")
        if stop_on_flag:
            C.report_and_exit(flagged[0][2], flagged[0][0])
        return 0
    print("[~] 未自动匹配 flag, 列出评分最高的几个候选:")
    for name, t in cands[:5]:
        snippet = (t[:80] + "...") if len(t) > 80 else t
        print(f"    [{name}] {snippet!r}")
    return 0


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("usage: python classical.py <ciphertext>")
        sys.exit(1)
    run(sys.argv[1])
