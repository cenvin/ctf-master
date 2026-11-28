#!/usr/bin/env python3
# modular.py - 数论/代数核心 (纯 stdlib, CTF crypto 通用)
# 提供: gcd/egcd/modinv/素数判定/平方根/CRT/jacobi/Tonelli-Shanks/
#       Pollard rho / p-1 / 连分数(Wiener) / 素数列表
import math
import random
import sys


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def egcd(a, b):
    if b == 0:
        return (a if a else 0, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def modinv(a, m):
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError("modinv: a 与 m 不互素")
    return x % m


def isqrt(n):
    if n < 0:
        raise ValueError("isqrt 负数")
    return math.isqrt(n)


def is_square(n):
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def is_prime(n, trials=40):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(trials):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_upto(limit):
    if limit < 2:
        return []
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            step = i
            sieve[i * i:limit + 1:step] = b"\x00" * ((limit - i * i) // step + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def crt(rems, mods):
    """解 x ≡ rems[i] (mod mods[i])，所有 mods 两两互素时成立。"""
    from functools import reduce
    M = reduce(lambda a, b: a * b, mods, 1)
    x = 0
    for r, m in zip(rems, mods):
        Mi = M // m
        x += r * Mi * modinv(Mi, m)
    return x % M


def jacobi(a, n):
    assert n > 0 and n % 2 == 1, "jacobi: n 必须为奇正整数"
    a %= n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def sqrtmod(a, p):
    """Tonelli-Shanks: 求 x^2 ≡ a (mod p)，p 为奇素数；无解返回 None。"""
    a %= p
    if a == 0:
        return 0
    if p == 2:
        return a
    if jacobi(a, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    if p % 8 == 5:
        x = pow(a, (p + 3) // 8, p)
        if (x * x - a) % p == 0:
            return x
        return (x * pow(2, (p - 1) // 4, p)) % p
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while jacobi(z, p) != -1:
        z += 1
    c = pow(z, q, p)
    x = pow(a, (q + 1) // 2, p)
    t = pow(a, q, p)
    m = s
    while t != 1:
        i, e = 0, t
        while e != 1 and i < m:
            e = (e * e) % p
            i += 1
        if i == m:
            return None
        b = pow(c, 1 << (m - i - 1), p)
        x = (x * b) % p
        c = (b * b) % p
        t = (t * c) % p
        m = i
    return x


def pollard_rho(n, max_iter=1 << 20):
    if n % 2 == 0:
        return 2
    if is_prime(n):
        return n
    while True:
        x = random.randrange(2, n)
        y = x
        c = random.randrange(1, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
            max_iter -= 1
            if max_iter <= 0:
                break
        if d != n and d != 1:
            return d


def pollard_pm1(n, B=100000):
    """若某因子 p 满足 p-1 是 B-光滑，则返回该因子。"""
    if n % 2 == 0:
        return 2
    a = 2
    for p in primes_upto(B):
        pe = p
        while pe * p <= B:
            pe *= p
        a = pow(a, pe, n)
    d = gcd(a - 1, n)
    return d if 1 < d < n else None


def factor(n, timeout_factors=20):
    """试除 + Pollard rho 递归分解，返回素因子列表(含重复)。"""
    out = []
    def rec(m):
        m = abs(m)
        if m == 1:
            return
        if is_prime(m):
            out.append(m)
            return
        if m % 2 == 0:
            out.append(2)
            rec(m // 2)
            return
        d = pollard_rho(m)
        if d == m or d is None:
            out.append(m)
            return
        rec(d)
        rec(m // d)
    rec(n)
    return sorted(out)


def continued_fraction(a, b):
    cf = []
    while b:
        cf.append(a // b)
        a, b = b, a % b
    return cf


def convergents(cf):
    convs = []
    for i in range(len(cf)):
        num, den = cf[i], 1
        for j in range(i - 1, -1, -1):
            num, den = cf[j] * num + den, num
        convs.append((num, den))
    return convs


def gen_prime(bits):
    while True:
        n = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(n):
            return n


# 简易测试桩
if __name__ == "__main__":
    print("gcd(12,18)=", gcd(12, 18))
    print("modinv(3,11)=", modinv(3, 11))
    print("sqrtmod(4,7)=", sqrtmod(4, 7))
    print("crt([2,3],[3,5])=", crt([2, 3], [3, 5]))
    print("factor(15*7*13)=", factor(15 * 7 * 13))
    print("OK")
