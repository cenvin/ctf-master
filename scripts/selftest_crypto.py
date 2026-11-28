#!/usr/bin/env python3
# _selftest.py - ctf_crypto 离线自检 (不触发 os._exit, 直接断言)
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import modular as M
import rsa_attacks as R
import encoding
import classical
import hashid
import mt19937
import crypto_common as C

ok = True


def check(name, cond):
    global ok
    print("PASS " if cond else "FAIL ", name)
    if not cond:
        ok = False


# --- Wiener (small d) ---
p = M.gen_prime(512)
q = M.gen_prime(512)
n = p * q
phi = (p - 1) * (q - 1)
for d in range(3, 100000, 2):
    if M.gcd(d, phi) == 1:
        break
e = M.modinv(d, phi)
m = int.from_bytes(b"flag{wiener_works_123}", "big")
c = pow(m, e, n)
name, m2 = R.run_single(n, e, c)
check("wiener recovers m", m2 == m)

# --- Fermat (close primes) ---
p = M.gen_prime(256)
q = p + 2000
while not M.is_prime(q):
    q += 2
n = p * q
f = R.fermat(n)
check("fermat factors", f is not None and f[0] * f[1] == n)

# --- common factor ---
p1 = M.gen_prime(256)
q1 = M.gen_prime(256)
q2 = M.gen_prime(256)
n1 = p1 * q1
n2 = p1 * q2
e1 = e2 = 65537
m = int.from_bytes(b"flag{common_factor_ok}", "big")
c1 = pow(m, e1, n1)
res = R.common_factor([{"n": n1, "e": e1, "c": c1}, {"n": n2, "e": e2, "c": 0}])
check("common_factor recovers m", res == m)

# --- broadcast e=3 ---
e = 3
ns = []
m = int.from_bytes(b"flag{broadcast_e3_xyz}", "big")
for _ in range(3):
    pp = M.gen_prime(256)
    qq = M.gen_prime(256)
    ns.append(pp * qq)
assert m < min(ns)
cs = [pow(m, e, ni) for ni in ns]
res = R.broadcast([{"n": ns[i], "e": e, "c": cs[i]} for i in range(3)], e)
check("broadcast recovers m", res == m)

# --- encoding chain ---
flag = b"flag{encode_chain_test}"
enc = base64.b64encode(base64.b64encode(flag))
flags, _ = encoding.decode_chain(enc, stop_on_flag=False)
check("encoding chain finds flag", any(flag in f for f in flags))

# --- classical caesar ---
ct = classical.caesar("flag{classical_caesar_xyz}", 7)
cands = classical.decrypt_all(ct)
found = []
for _, t in cands:
    found += C.find_flags(t)
check("classical caesar found", any(b"flag{" in f for f in found))

# --- mt19937 predict ---
gen = mt19937.MT19937()
seq = [gen.next() for _ in range(624)]
gen2 = mt19937.MT19937.from_outputs(seq)
pred = [gen.next() for _ in range(10)]
pred2 = [gen2.next() for _ in range(10)]
check("mt19937 predict matches", pred == pred2)

# --- hashid ---
ids = hashid.identify("5f4dcc3b5aa765d61d8327deb882cf99")
check("hashid md5", any("MD5" in nm for nm, _ in ids))

# --- lcg crack ---
a, c, mod = 1103515245, 12345, 2 ** 31
s = 12345
seq = []
for _ in range(8):
    s = (a * s + c) % mod
    seq.append(s)
res = mt19937.crack_lcg(seq)
check("lcg crack m", res and res["m"] == mod and res["a"] == a and res["c"] == c)

print("\n" + ("ALL PASS" if ok else "SOME FAILED"))
sys.exit(0 if ok else 1)
