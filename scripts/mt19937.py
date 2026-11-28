#!/usr/bin/env python3
# mt19937.py - Mersenne Twister (MT19937-32) 状态恢复 / LCG 破解 (纯 stdlib)
# 用法:
#   python mt19937.py predict <out1> <out2> ... <out624>   预测后续输出
#   python mt19937.py lcg <s0> <s1> <s2> <s3> ...           恢复 a/c/m 并预测下一个
import sys
import math
import modular as M


def _unshift_right(y, shift):
    res = y
    for _ in range(32):
        res = y ^ (res >> shift)
    return res


def _unshift_left(y, shift, mask):
    res = y
    for _ in range(32):
        res = y ^ ((res << shift) & mask)
    return res


def untemper(y):
    """从 MT19937 输出反推其内部状态字。"""
    y = _unshift_right(y, 18)
    y = _unshift_left(y, 15, 0xEFC60000)
    y = _unshift_left(y, 7, 0x9D2C5680)
    y = _unshift_right(y, 11)
    return y & 0xFFFFFFFF


class MT19937:
    N = 624
    M = 397
    A = 0x9908B0DF
    UPPER = 0x80000000
    LOWER = 0x7FFFFFFF

    def __init__(self, state=None):
        self.state = list(state) if state else [0] * self.N
        self.index = 0 if state else self.N

    @classmethod
    def from_outputs(cls, outputs):
        if len(outputs) < 624:
            raise ValueError("需要至少 624 个连续 32-bit 输出")
        state = [untemper(int(o) & 0xFFFFFFFF) for o in outputs[:624]]
        # 前 624 个输出对应 index=0 起生成的序列, 直接续算即可
        gen = cls(state)
        # 先"消费"掉前 624 个以对齐 (它们已被观测)
        for _ in range(624):
            gen.next()
        return gen

    def _twist(self):
        for i in range(self.N):
            y = (self.state[i] & self.UPPER) | (self.state[(i + 1) % self.N] & self.LOWER)
            yy = y >> 1
            if y & 1:
                yy ^= self.A
            self.state[i] = self.state[(i + self.M) % self.N] ^ yy
        self.index = 0

    def next(self):
        if self.index >= self.N:
            self._twist()
        y = self.state[self.index]
        y ^= (y >> 11)
        y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000
        y ^= (y >> 18)
        self.index += 1
        return y & 0xFFFFFFFF


def crack_lcg(seq):
    """恢复 LCG: s_{n+1} = (a*s_n + c) mod m。需 >=4 个连续输出。"""
    if len(seq) < 4:
        return None
    seq = [int(x) for x in seq]
    d = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    m = 0
    for i in range(len(d) - 1):
        for j in range(i + 1, len(d) - 1):
            val = abs(d[i + 1] * d[j] - d[i] * d[j + 1])
            if val:
                m = math.gcd(m, val)
    if m <= 1:
        return None
    # 求 a: d[1] = a*d[0] mod m
    for off in range(len(d) - 1):
        try:
            a = (d[off + 1] * M.modinv(d[off] % m, m)) % m
        except ValueError:
            continue
        # 校验
        if all((d[k + 1] - a * d[k]) % m == 0 for k in range(len(d) - 1)):
            c = (seq[1] - a * seq[0]) % m
            return {"m": m, "a": a, "c": c,
                    "next": (a * seq[-1] + c) % m}
    return None


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    mode = sys.argv[1]
    if mode == "predict":
        outs = [int(x) for x in sys.argv[2:]]
        gen = MT19937.from_outputs(outs)
        print("[✓] 已重建 MT19937 状态, 后续 10 个预测输出:")
        for _ in range(10):
            print("   ", gen.next())
        return 0
    if mode == "lcg":
        res = crack_lcg(sys.argv[2:])
        if not res:
            print("[x] LCG 恢复失败 (需 >=4 个连续输出)")
            return 1
        print(f"[✓] m={res['m']}  a={res['a']}  c={res['c']}")
        print(f"    next = {res['next']}")
        return 0
    print("未知 mode:", mode)
    return 1


if __name__ == "__main__":
    sys.exit(main())
