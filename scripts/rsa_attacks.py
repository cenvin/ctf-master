#!/usr/bin/env python3
# rsa_attacks.py - RSA 常见攻击 (纯 stdlib)
# 用法:
#   单题:        python rsa_attacks.py N E C [--phi PHI] [--d D]
#   多 n 题:     python rsa_attacks.py --json challenge.json
#   challenge.json 结构:
#     {"n":..,"e":..,"c":..} 或
#     {"n":..,"e":..,"c":..,"phi":..} / {"...","d":..} 或
#     {"keys":[{"n","e","c"}, ...]}   # 用于 gcd共因子/共模/小e广播
# 命中 flag 立即打印 >>> flag 并退出。
import argparse
import json
import sys
import modular as M
import crypto_common as C


def iroot(x, n):
    if x <= 0:
        return 0 if x == 0 else None
    lo, hi = 0, 1
    while hi ** n <= x:
        hi <<= 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** n < x:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def int_to_bytes(m):
    length = (m.bit_length() + 7) // 8
    return m.to_bytes(length or 1, "big")


def wiener(e, n):
    cf = M.continued_fraction(e, n)
    for k, d in M.convergents(cf):
        if k == 0:
            continue
        if (e * d - 1) % k:
            continue
        phi = (e * d - 1) // k
        b = n - phi + 1
        disc = b * b - 4 * n
        if disc >= 0 and M.is_square(disc):
            return d
    return None


def fermat(n, max_iter=200000):
    a = M.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(max_iter):
        b2 = a * a - n
        if M.is_square(b2):
            b = M.isqrt(b2)
            return (a - b, a + b)
        a += 1
    return None


def common_factor(keys):
    ns = [k["n"] for k in keys]
    es = [k.get("e", None) for k in keys]
    cs = [k["c"] for k in keys]
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            g = M.gcd(ns[i], ns[j])
            if 1 < g < ns[i]:
                p, q = g, ns[i] // g
                phi = (p - 1) * (q - 1)
                ei = es[i] or 65537
                d = M.modinv(ei, phi)
                return pow(cs[i], d, ns[i])
    return None


def common_modulus(n, e1, c1, e2, c2):
    g, a, b = M.egcd(e1, e2)
    if g != 1:
        return None
    m1 = M.modinv(c1, n) if a < 0 else c1
    m2 = M.modinv(c2, n) if b < 0 else c2
    a, b = abs(a), abs(b)
    return (pow(m1, a, n) * pow(m2, b, n)) % n


def broadcast(keys, e):
    if len(keys) < e:
        return None
    rems = [k["c"] for k in keys[:e]]
    mods = [k["n"] for k in keys[:e]]
    if any(M.gcd(mods[i], mods[j]) != 1
           for i in range(e) for j in range(i + 1, e)):
        return None
    M_ = M.crt(rems, mods)
    root = iroot(M_, e)
    if root is None:
        return None
    # 可能是 m 或 m + k*N；校验 e 次方
    for cand in (root, root + 1):
        if pow(cand, e, mods[0]) == rems[0] % mods[0]:
            return cand
    return root


def known_phi(n, phi, c, e):
    b = n - phi + 1
    disc = b * b - 4 * n
    if disc < 0 or not M.is_square(disc):
        return None
    p = (b + M.isqrt(disc)) // 2
    q = n // p
    if p * q != n:
        return None
    d = M.modinv(e, phi)
    return pow(c, d, n)


def known_d(c, d, n):
    return pow(c, d, n)


def pollard_pm1_attack(n, e, c, B=200000):
    f = M.pollard_pm1(n, B)
    if not f:
        return None
    p, q = f, n // f
    phi = (p - 1) * (q - 1)
    d = M.modinv(e, phi)
    return pow(c, d, n)


def roca(n, e, c):
    """ROCA (Infineon) 检测+利用: 仅当 n 形如 p=k*M+(65537^a mod M) 且 M 含 2^a*3^b*5^c*7^d*...。
    完整利用需 Coppersmith, 这里做初步检测并提示, 不自动求解。"""
    # 简易启发: 检查 n 是否可被小素数幂高次整除的近似
    # 真利用成本高, 交给 sage/相关工具; 此处返回 None 并打印提示
    sys.stderr.write("[*] ROCA 需 Coppersmith, 建议用 roca-detect / sage。已跳过。\n")
    return None


def run_single(n, e, c, phi=None, d=None):
    """依次尝试单密钥攻击, 返回 (攻击名, m) 或 (None, None)。"""
    tries = []
    if d is not None:
        tries.append(("known_d", lambda: known_d(c, d, n)))
    if phi is not None:
        tries.append(("known_phi", lambda: known_phi(n, phi, c, e)))
    tries.append(("wiener", lambda: (lambda dd: pow(c, dd, n) if dd else None)(wiener(e, n))))
    tries.append(("fermat", lambda: (lambda f: (lambda p, q: pow(c, M.modinv(e, (p - 1) * (q - 1)), n))(f[0], f[1]) if f else None)(fermat(n))))
    tries.append(("pollard_p-1", lambda: pollard_pm1_attack(n, e, c)))
    for name, fn in tries:
        try:
            m = fn()
        except Exception as ex:
            sys.stderr.write(f"    [!] {name} 异常: {ex}\n")
            continue
        if m is not None:
            return name, m
    return None, None


def solve(challenge):
    """challenge 为 dict。返回 (name, m) 或 (None, None)。"""
    # 多密钥题
    if "keys" in challenge and isinstance(challenge["keys"], list):
        keys = challenge["keys"]
        e_ref = keys[0].get("e", 65537)
        # 共模
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                if keys[i]["n"] == keys[j]["n"] and keys[i]["e"] != keys[j]["e"]:
                    m = common_modulus(keys[i]["n"], keys[i]["e"], keys[i]["c"],
                                       keys[j]["e"], keys[j]["c"])
                    if m is not None:
                        return "common_modulus", m
        # 小 e 广播
        by_e = {}
        for k in keys:
            by_e.setdefault(k.get("e", 65537), []).append(k)
        for e, ks in by_e.items():
            if e >= 2 and len(ks) >= e:
                m = broadcast(ks, e)
                if m is not None:
                    return f"broadcast_e{e}", m
        # gcd 共因子
        m = common_factor(keys)
        if m is not None:
            return "common_factor", m

    n = challenge.get("n")
    e = challenge.get("e", 65537)
    c = challenge.get("c")
    if n is not None and c is not None:
        return run_single(n, e, c, challenge.get("phi"), challenge.get("d"))
    return None, None


def main():
    ap = argparse.ArgumentParser(description="RSA 常见攻击")
    ap.add_argument("n", nargs="?", type=int, help="模数 n")
    ap.add_argument("e", nargs="?", type=int, help="公钥 e")
    ap.add_argument("c", nargs="?", type=int, help="密文 c")
    ap.add_argument("--phi", type=int)
    ap.add_argument("--d", type=int)
    ap.add_argument("--json", help="challenge.json 路径")
    args = ap.parse_args()
    print(C.BANNER)

    if args.json:
        with open(args.json, encoding="utf-8") as f:
            ch = json.load(f)
    elif None not in (args.n, args.e, args.c):
        ch = {"n": args.n, "e": args.e, "c": args.c, "phi": args.phi, "d": args.d}
    else:
        ap.error("需提供 n e c 或 --json")
        return 1

    name, m = solve(ch)
    if name is None or m is None:
        print("[x] 内置攻击均未解出。可尝试: 更大 B 的 Pollard p-1 / ROCA(sage) / 未知 e 爆破。")
        return 1
    mb = int_to_bytes(m)
    print(f"[✓] 攻击成功: {name}")
    print(f"    m (int) = {m}")
    print(f"    m (bytes) = {mb!r}")
    flags = C.find_flags(mb)
    if flags:
        C.report_and_exit(flags, name)
    print("[~] 解出明文但未匹配到 flag 形态, 明文见上。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
