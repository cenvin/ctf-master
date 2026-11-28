#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rsa_extra.py - RSA 五类「给的东西不标准」题型一键求解（纯 stdlib，除 factordb 需联网）

覆盖（对应 2026-11-12 晚 4 道 RSA 题 + RSA5 卡点）：
  1. --dp      已知 dp（= d mod p-1），反推 p 与 e        —— RSA1 那类
  2. --small-e e=3/5 且 m^e < n，直接开 e 次方           —— Dangerous RSA
  3. --p --q   已知 p、q、e，直接求 d 解密               —— basic rsa
  4. --pq-sum  已知 p+q 与 (p+1)(q+1)（=phi），先解出 n   —— BabyRSA(GUET)
  5. --factordb / --rho / --fermat   n 分解兜底          —— RSA5

示例：
  python3 rsa_extra.py --n N --e 65537 --c C --dp DP
  python3 rsa_extra.py --n N --e 3 --c C --small-e
  python3 rsa_extra.py --p P --q Q --e 65537 --c C
  python3 rsa_extra.py --pq-sum 1234 --phi 5678 --e 65537 --c C
  python3 rsa_extra.py --n N --factordb

输出统一为：`[+] flag = ...` / `[+] m = ...`，并在拿到字节串时自动搜 flag{...}。
"""
import argparse
import json
import math
import re
import sys
import urllib.request


# ---------------- 基础工具 ----------------
def iroot(x, n):
    """整数 n 次根（向下取整），纯整数牛顿法，避免浮点溢出。"""
    if x < 0:
        raise ValueError("negative")
    if x in (0, 1):
        return x
    hi = 1 << ((x.bit_length() + n - 1) // n + 1)
    lo = 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** n <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def to_bytes(m):
    if m == 0:
        return b"\x00"
    return m.to_bytes((m.bit_length() + 7) // 8, "big")


def show(m, label="m"):
    """打印整数解，并尝试按字节串解读（大端 / 小端都试）。"""
    print("[+] %s = %d" % (label, m))
    for order in ("big", "little"):
        try:
            b = m.to_bytes((m.bit_length() + 7) // 8 or 1, order)
        except OverflowError:
            continue
        txt = b.decode("utf-8", "replace")
        if sum(32 <= c < 127 for c in b) / max(1, len(b)) > 0.85 and len(b) >= 4:
            print("[+] %s as bytes(%s) = %r" % (label, order, txt))
            hit = re.search(r"flag\{[^}]{0,80}\}", txt, re.I)
            if hit:
                print("[+] FLAG: %s" % hit.group())
    return m


def parse_int(v):
    """支持十进制 / 0x 十六进制 / 0b。"""
    if v is None:
        return None
    s = str(v).strip().replace("_", "")
    return int(s, 0) if s.lower().startswith(("0x", "0b", "0o")) else int(s)


# ---------------- 1. dp 泄露 ----------------
def attack_dp(n, e, c, dp):
    """dp = d mod (p-1) → 对 k∈[1,e) 试 p = (dp*e-1)/k + 1。e 通常 65537，秒出。"""
    for k in range(1, e):
        if (dp * e - 1) % k:
            continue
        p = (dp * e - 1) // k + 1
        if p > 1 and n % p == 0:
            q = n // p
            phi = (p - 1) * (q - 1)
            d = pow(e, -1, phi)
            print("[+] dp 攻击成功: k=%d\n[+] p = %d\n[+] q = %d\n[+] d = %d" % (k, p, q, d))
            return show(pow(c, d, n))
    print("[-] dp 攻击失败（检查 dp 是否真的是 d mod (p-1)，或 e 是否过大）")
    return None


# ---------------- 2. 小 e 直接开方 ----------------
def attack_small_e(n, e, c):
    m = iroot(c, e)
    if m ** e == c:
        print("[+] 小 e 开方成功（m^e == c，无需模逆）")
        return show(m)
    print("[-] m^e != c，说明发生过取模；改用 --p/--q 或 --factordb 分解 n")
    return None


# ---------------- 3. 已知 p q ----------------
def attack_pq(p, q, e, c):
    n = p * q
    phi = (p - 1) * (q - 1)
    try:
        d = pow(e, -1, phi)
    except ValueError:
        print("[-] e 与 phi 不互素，试 lcm 形式或检查 e")
        return None
    print("[+] n = %d\n[+] d = %d" % (n, d))
    return show(pow(c, d, n))


# ---------------- 4. p+q 与 phi ----------------
def attack_pq_sum(s, f, e, c):
    """已知 p+q=s 与某个 (p±1)(q±1)=f。

    两种常见变体，自动判：
      A) f=(p+1)(q+1)=pq+s+1  → n = f - s - 1   （GUET BabyRSA 给的就是这个）
      B) f=(p-1)(q-1)=pq-s+1  → n = f + s - 1   （标准 phi）
    判据：解 x^2 - s x + n = 0 判别式须为完全平方，且 p*q == n。
    """
    for tag, n in (("(p+1)(q+1)", f - s - 1), ("(p-1)(q-1)", f + s - 1)):
        if n <= 0:
            continue
        disc = s * s - 4 * n
        if disc < 0:
            continue
        r = iroot(disc, 2)
        if r * r != disc:
            continue
        p, q = (s + r) // 2, (s - r) // 2
        if p * q != n or p <= 1 or q <= 1:
            continue
        print("[+] 命中变体 f=%s\n[+] n = %d\n[+] p = %d\n[+] q = %d" % (tag, n, p, q))
        return attack_pq(p, q, e, c)
    print("[-] p+q 与 f 不自洽（两种变体的判别式都不是完全平方），检查数值")
    return None


# ---------------- 5. 分解兜底 ----------------
def factor_rho(n, tries=8, limit=2_000_000):
    """Pollard rho + Brent，适合 ~40 位以内的因子。"""
    import random
    if n % 2 == 0:
        return 2
    for cseed in range(1, tries + 1):
        x = y = random.randrange(2, n - 1)
        d = 1
        f = lambda v: (v * v + cseed) % n
        cnt = 0
        while d == 1 and cnt < limit:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
            cnt += 1
        if 1 < d < n:
            return d
    return None


def factor_trial(n, bound=100000):
    """小因子试除，命中即返回（RSA5 若含小 q 立刻出）。"""
    if n % 2 == 0:
        return 2
    d = 3
    while d <= bound and d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return None


def factor_fermat(n, iters=5_000_000):
    a = iroot(n, 2)
    if a * a < n:
        a += 1
    for _ in range(iters):
        b2 = a * a - n
        b = iroot(b2, 2)
        if b * b == b2:
            return a - b
        a += 1
    return None


def factor_factordb(n):
    """factordb 已收录的 n 直接查表（这道 RSA5 一类最常见的破局点）。"""
    url = "http://factordb.com/api?query=%d" % n
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            d = json.load(r)
    except Exception as e:
        print("[-] factordb 请求失败: %s" % e)
        return None
    status = d.get("status")
    fs = d.get("factors") or []
    print("[*] factordb status=%s factors=%s" % (status, fs))
    if status in ("FF", "P") and fs:
        return [int(p) for p, _ in fs], status
    return None


# ---------------- 主流程 ----------------
def main():
    ap = argparse.ArgumentParser(description="RSA 非标准参数题型求解")
    ap.add_argument("--n", type=parse_int)
    ap.add_argument("--e", type=parse_int, default=65537)
    ap.add_argument("--c", type=parse_int)
    ap.add_argument("--p", type=parse_int)
    ap.add_argument("--q", type=parse_int)
    ap.add_argument("--dp", type=parse_int)
    ap.add_argument("--pq-sum", type=parse_int, dest="pq_sum")
    ap.add_argument("--phi", type=parse_int)
    ap.add_argument("--small-e", action="store_true", dest="small_e")
    ap.add_argument("--factordb", action="store_true")
    ap.add_argument("--rho", action="store_true")
    ap.add_argument("--fermat", action="store_true")
    ap.add_argument("--trial", type=parse_int, help="小因子试除上界，默认 100000")
    a = ap.parse_args()

    if a.dp and a.n and a.c:
        return 0 if attack_dp(a.n, a.e, a.c, a.dp) is not None else 2
    if a.p and a.q and a.c:
        return 0 if attack_pq(a.p, a.q, a.e, a.c) is not None else 2
    if a.pq_sum and a.phi and a.c:
        return 0 if attack_pq_sum(a.pq_sum, a.phi, a.e, a.c) is not None else 2
    if a.small_e and a.c:
        return 0 if attack_small_e(a.n or 0, a.e, a.c) is not None else 2

    if not a.n:
        ap.print_help()
        return 1

    # 分解路径
    n = a.n
    fac = None
    if a.trial or not (a.rho or a.fermat or a.factordb):
        fac = factor_trial(n, a.trial or 100000)
        if fac:
            print("[+] 小因子试除命中: %d" % fac)
    if not fac and a.rho:
        fac = factor_rho(n)
        if fac:
            print("[+] Pollard rho 命中: %d" % fac)
    if not fac and a.fermat:
        fac = factor_fermat(n)
        if fac:
            print("[+] Fermat 命中: %d" % fac)
    if not fac and a.factordb:
        got = factor_factordb(n)
        if got:
            primes, _ = got
            from functools import reduce
            fac = primes[0] if len(primes) > 1 else None
            if fac and a.c:
                p = primes[0]
                q = reduce(lambda x, y: x * y, primes[1:])
                return 0 if attack_pq(p, q, a.e, a.c) is not None else 2
    if not fac:
        print("[-] 未分解成功。下一步：确认题意是否给了 dp/dq/phi/公因子线索；"
              "或把 n 贴 factordb 网页人工看状态（C=复合未分解）")
        return 2
    q = n // fac
    if not a.c:
        print("[+] p = %d\n[+] q = %d" % (fac, q))
        return 0
    return 0 if attack_pq(fac, q, a.e, a.c) is not None else 2


if __name__ == "__main__":
    sys.exit(main())
