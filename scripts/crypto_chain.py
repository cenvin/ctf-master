#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""crypto_chain.py - 古典/编码/弱哈希的「一条链」求解器

设计原则：CTF 的古典密码题很少单独出现，多是**一串链**（Morse→hex→ASCII、
异或→base64→明文、残缺 MD5→爆破）。本脚本把链式判断做进去，省掉「解一步就断」的反复。

子命令：
  morse   摩斯解码；自动识别「a~f 组成 → 当 hex 再转 ASCII」这条高频链
  xor     逐字节异或；支持已知 key、单字节爆破、等长 key
  md5mask 残缺 MD5（? 占位）掩码爆破，例如 3 位未知大写字母
  rabbit  crypto-js Rabbit（含 Salted__ 的 OpenSSL 格式），走 node + crypto-js
  ic      重合指数，判「单表替换」还是「多表替换」
  subst   单表替换爬山求解（内置英文 bigram 评分）

示例：
  python3 crypto_chain.py morse ".... . .-.. .-.. ---" --hex-chain
  python3 crypto_chain.py xor --cipher 0a1b2c --key 0f0e
  python3 crypto_chain.py md5mask --hash 'e2f?c?8?0?2?4?6?8?0?2?4?6?8?0?2?4?6'  # ? 处 A-Z 爆破
  python3 crypto_chain.py rabbit 'U2FsdGVkX1/+ydnDPowGbjjJXhZxm2MP2AgI' --password Rabbit
  python3 crypto_chain.py ic CUBCGXGUGXWREXIPOYAOEYFIGXWRXCHTKHFCOHCFDUCGTXZOHIXOEOWMEHZO
  python3 crypto_chain.py subst CUBCGXGUGXWREXIPOYAOEYFIGXWRXCHTKHFCOHCFDUCGTXZOHIXOEOWMEHZO
"""
import argparse
import hashlib
import itertools
import json
import math
import os
import random
import re
import string
import subprocess
import sys
import tempfile

MORSE = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
    "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
    "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z", "-----": "0", ".----": "1", "..---": "2",
    "...--": "3", "....-": "4", ".....": "5", "-....": "6", "--...": "7",
    "---..": "8", "----.": "9", "..--..": "?", "-.-.--": "!", "-..-.": "/",
    "-....-": "-", ".--.-.": "@", "---...": ":", "-.--.": "(", "-.--.-": ")",
}

FLAG_RE = re.compile(r"flag\{[^}]{0,80}\}", re.I)


def flag_of(s):
    m = FLAG_RE.search(s or "")
    return m.group() if m else None


# ---------------- morse ----------------
def cmd_morse(a):
    raw = a.text if a.text != "-" else sys.stdin.read()
    raw = raw.strip()
    # 三种写法都要认：空格分词 / 斜杠分字 / 无分隔
    tokens = re.split(r"\s+", raw)
    if all(set(t) <= set(".-") for t in tokens if t):
        plain = "".join(MORSE.get(t, "?") for t in tokens)
    else:
        # 可能是 "%u"、"&#"、或者 01 表示
        plain = raw
    print("[*] morse 直解: %s" % plain)

    if not a.hex_chain:
        f = flag_of(plain)
        print("[+] FLAG: %s" % f if f else "[*] 未见 flag，试试 --hex-chain")
        return 0

    # 关键链：解出来只有 0-9a-f → 它其实是 hex，再转一次 ASCII
    stray = set(re.sub(r"[0-9a-fA-F\s{}_\-]", "", plain))
    if stray:
        print("[-] 解出的串含 a-f/0-9 之外的字符 %s，不是 hex 链；"
              "先看 morse 是否解错（分隔符/大小写）" % "".join(sorted(stray))[:20])
        return 2
    body = re.sub(r"[^0-9a-fA-F]", "", plain)
    if len(body) % 2:
        print("[-] hex 位数为奇数，无法两两配对")
        return 2
    try:
        b = bytes.fromhex(body)
    except ValueError as e:
        print("[-] hex 解码失败: %s" % e)
        return 2
    txt = b.decode("utf-8", "replace")
    print("[+] hex(%d) -> %r" % (len(b), txt))
    f = flag_of(txt)
    if f:
        print("[+] FLAG: %s" % f)
    return 0


# ---------------- xor ----------------
def _printable_ratio(b):
    return sum(32 <= c < 127 or c in (9, 10, 13) for c in b) / max(1, len(b))


def cmd_xor(a):
    data = bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", a.cipher))
    if a.key:
        key = bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", a.key)) if re.fullmatch(
            r"[0-9a-fA-F]+", a.key) and len(a.key) % 2 == 0 else a.key.encode()
        out = bytes(b ^ key[i % len(key)] for i, b in enumerate(data))
        print("[*] key=%r -> %r" % (key, out[:200]))
        f = flag_of(out.decode("utf-8", "replace"))
        print("[+] FLAG: %s" % f if f else "[*] key 不对或还需二次解码")
        return 0

    # 等长 key（key 长度 == 密文长度）先试：这是「异性相吸」那类题的形态
    if a.xor_with:
        other = bytes.fromhex(re.sub(r"[^0-9a-fA-F]", "", a.xor_with))
        out = bytes(x ^ y for x, y in zip(data, other))
        print("[*] 与等长串异或 -> %r" % out[:200])
        f = flag_of(out.decode("utf-8", "replace"))
        if f:
            print("[+] FLAG: %s" % f)
            return 0

    best = []
    for k in range(256):
        out = bytes(b ^ k for b in data)
        best.append((_printable_ratio(out), k, out))
    best.sort(reverse=True)
    for ratio, k, out in best[:5]:
        txt = out.decode("utf-8", "replace")
        mark = "  <== FLAG" if flag_of(txt) else ""
        print("[*] key=0x%02x ratio=%.2f %r%s" % (k, ratio, txt[:120], mark))
    return 0


# ---------------- md5 mask ----------------
def cmd_md5mask(a):
    """hash 侧用 ? 表示看不见的位；爆破的是**明文**候选。

    两种给法：
      --template 'flag{???}'  明文里 ? 处枚举 charset（最常用）
      --len 3 --charset A-Z   直接枚举所有 3 位候选
    """
    mask = a.hash.strip().lower()
    if len(mask) != 32:
        print("[!] 掩码长度 %d != 32，残缺 MD5 按 32 位算，? 也算一位" % len(mask))
    charset = a.charset
    charset = {"A-Z": string.ascii_uppercase, "a-z": string.ascii_lowercase,
               "0-9": string.digits, "a-f": "0123456789abcdef",
               "hex": "0123456789abcdef"}.get(charset, charset)

    if a.template:
        slots = [i for i, c in enumerate(a.template) if c in "?*"]
        prefix, tmpl = None, a.template
    else:
        slots = list(range(a.length or 3))
        tmpl, prefix = "?" * (a.length or 3), a.prefix or ""

    total = len(charset) ** len(slots)
    print("[*] 明文 %d 个未知位，字符集 %d 种，组合 %d" % (len(slots), len(charset), total))
    if total > 30_000_000:
        print("[-] 组合过大，先缩小字符集")
        return 2

    untested = sum(1 for c in mask if c in "?*")
    found = None
    for combo in itertools.product(charset, repeat=len(slots)):
        if a.template:
            buf = list(tmpl)
            for pos, ch in zip(slots, combo):
                buf[pos] = ch
            cand = "".join(buf)
        else:
            cand = prefix + "".join(combo)
        h = hashlib.md5(cand.encode()).hexdigest()
        if all(m in "?*" or m == h[i] for i, m in enumerate(mask)):
            found = (cand, h)
            break
    if found:
        print("[+] 命中明文: %r" % found[0])
        print("[+] 完整 MD5: %s" % found[1])
        print("[*] 提交时通常直接交这个 32 位 MD5（题目说「答案就是 md5」时），或交明文，看题面")
        return 0
    print("[-] 未命中（%d 位未知）。检查：未知位位置是否确实在明文里、charset 是否含大小写/数字" % untested)
    return 2


# ---------------- rabbit（走 node + crypto-js） ----------------
RABBIT_JS = r"""
const path = require('path');
let C;
for (const p of [process.env.CJ, path.join(process.env.HOME||'', '.ctf_node/node_modules/crypto-js'),
                 '/tmp/node_modules/crypto-js', 'crypto-js']) {
  try { C = require(p); break; } catch (e) {}
}
if (!C) { console.error('NO_CRYPTO_JS'); process.exit(3); }
const ct = process.argv[1];
const pws = JSON.parse(process.argv[2]);
const algs = ['Rabbit','RabbitLegacy','RC4','RC4Drop','AES','DES','TripleDES'];
const out = [];
for (const a of algs) {
  if (!C[a]) continue;
  for (const p of pws) {
    try {
      const r = C[a].decrypt(ct, p);
      const s = r.toString(C.enc.Utf8);
      if (s && /^[\x09\x0a\x0d\x20-\x7e\u4e00-\u9fa5]{3,}$/.test(s)) out.push({alg:a, key:p, text:s});
    } catch (e) {}
  }
}
console.log(JSON.stringify(out.slice(0, 20)));
"""


def cmd_rabbit(a):
    pws = [a.password] if a.password else [
        "Rabbit", "rabbit", "RABBIT", "flag", "Flag", "ctf", "CTF", "key",
        "password", "admin", "123456", "buuctf", "BUUCTF", "test", "",
    ]
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(RABBIT_JS)
        js = f.name
    try:
        r = subprocess.run(["node", js, a.cipher, json.dumps(pws)],
                           capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        print("[-] 无 node。先跑 scripts/sandbox_bootstrap.sh 装 crypto-js")
        return 2
    if r.returncode == 3:
        print("[-] node 在但找不到 crypto-js。执行：npm i crypto-js --prefix ~/.ctf_node")
        return 2
    try:
        hits = json.loads(r.stdout or "[]")
    except Exception:
        print("[-] node 输出异常: %s" % (r.stdout or r.stderr)[:300])
        return 2
    if not hits:
        print("[-] 未解出。口令不对：用 --password 指定，或把题面提示的口令放进字典")
        return 2
    for h in hits:
        print("[+] %s key=%r -> %r" % (h["alg"], h["key"], h["text"]))
        f = flag_of(h["text"])
        if f:
            print("[+] FLAG: %s" % f)
    return 0


# ---------------- IC ----------------
def cmd_ic(a):
    s = re.sub(r"[^A-Za-z]", "", a.text).upper()
    n = len(s)
    if n < 2:
        print("[-] 文本太短")
        return 2
    from collections import Counter
    c = Counter(s)
    ic = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
    print("[*] 长度 %d，IC = %.4f" % (n, ic))
    short = n < 120
    if short:
        print("[!] n=%d 偏短，IC 估计方差大：先按单表试 subst，解不出再按周期分解" % n)
    if ic > 0.060:
        print("[+] 判为**单表替换**（英文 IC≈0.066）→ 用 subst 或 --vigenere 之类单表工具")
    elif ic > 0.045:
        print("[?] 介于两者之间：可能是短文本噪声，或多表但周期较长")
    else:
        print("[+] 判为**多表替换**（Vigenere/自动密钥等，IC≈0.038）→ 先猜 key 长度再做逐列频率")
    # 附：最常见的字母对
    print("[*] 频次 top5: %s" % c.most_common(5))
    return 0


# ---------------- 单表替换爬山 ----------------
# 英文高频 bigram（对数权重，数值为经验频率，够用于排序）
BIGRAMS = {
    "th": 3.9, "he": 3.6, "in": 2.6, "er": 2.4, "an": 2.3, "re": 2.1, "on": 2.0,
    "at": 2.0, "en": 1.9, "nd": 1.8, "ti": 1.7, "es": 1.7, "or": 1.6, "te": 1.6,
    "of": 1.6, "ed": 1.5, "is": 1.5, "it": 1.5, "al": 1.5, "ar": 1.4, "st": 1.4,
    "to": 1.4, "nt": 1.3, "ng": 1.3, "se": 1.3, "ha": 1.3, "as": 1.2, "ou": 1.2,
    "io": 1.2, "le": 1.2, "ve": 1.2, "co": 1.1, "me": 1.1, "de": 1.1, "hi": 1.1,
    "ri": 1.1, "ro": 1.1, "ic": 1.1, "ne": 1.1, "ea": 1.0, "ra": 1.0, "ce": 1.0,
    "li": 1.0, "ch": 0.9, "ll": 0.9, "be": 0.9, "ma": 0.9, "si": 0.9, "om": 0.9,
    "ur": 0.8, "ca": 0.8, "el": 0.8, "ta": 0.8, "la": 0.8, "ns": 0.8, "di": 0.8,
}
# 常见三字母组合（词尾/词中高频），比 bigram 更能定住长词
TRIGRAMS = {
    "the": 8, "and": 6, "ing": 6, "ion": 5, "ent": 4, "her": 4, "for": 4,
    "tha": 4, "ere": 4, "ate": 3, "his": 3, "ter": 3, "hat": 3, "all": 3,
    "eth": 3, "ere": 3, "ver": 3, "oul": 3, "uld": 3, "ght": 3, "ick": 3,
    "qua": 2, "eve": 3, "ery": 3, "man": 3, "est": 3, "ons": 3, "ate": 3,
    "ast": 2, "own": 3, "row": 2, "own": 3, "ive": 3, "ity": 3, "men": 3,
    "not": 3, "now": 3, "ome": 3, "out": 3, "own": 3, "per": 3, "pro": 3,
    "rea": 3, "res": 3, "sed": 3, "sen": 2, "sta": 3, "str": 3, "ted": 3,
    "thi": 4, "tio": 4, "tly": 2, "und": 3, "use": 3, "ust": 3, "was": 4,
    "way": 2, "wer": 3, "whi": 4, "wit": 4, "you": 5, "lyt": 1, "edt": 1,
}
BIGRAMS.update({
    "qu": 0.9, "ck": 0.7, "gh": 0.6, "ph": 0.5, "wh": 0.7, "wr": 0.2,
    "kn": 0.2, "mb": 0.4, "ld": 0.7, "rd": 0.7, "mp": 0.6, "rk": 0.4,
    "sk": 0.3, "sp": 0.4, "sh": 0.7, "sl": 0.3, "sw": 0.2, "tw": 0.3,
    "dr": 0.5, "tr": 0.8, "pr": 0.7, "pl": 0.6, "bl": 0.6, "cl": 0.5,
    "fl": 0.5, "gl": 0.3, "fr": 0.5, "gr": 0.6, "br": 0.6, "cr": 0.5,
    "sc": 0.4, "sm": 0.3, "sn": 0.3, "ft": 0.5, "lt": 0.5, "rt": 0.7,
    "wn": 0.3, "ow": 0.9, "ew": 0.4, "aw": 0.3, "oy": 0.2, "ay": 0.5,
    "ey": 0.4, "uy": 0.1, "zy": 0.05, "fo": 0.7, "ox": 0.2, "ye": 0.3,
})
COMMON_WORDS = {"the", "and", "that", "have", "for", "not", "with", "you", "this",
                "but", "his", "from", "they", "she", "will", "one", "all", "would",
                "there", "their", "what", "out", "about", "who", "get", "which",
                "when", "make", "can", "like", "time", "just", "know", "take",
                "into", "your", "some", "them", "see", "other", "than", "then",
                "now", "look", "only", "come", "its", "over", "think", "also",
                "back", "after", "use", "two", "how", "our", "work", "first",
                "well", "way", "even", "new", "want", "because", "any", "these",
                "give", "day", "most", "us", "is", "are", "was", "were", "been",
                "has", "had", "do", "does", "did", "if", "so", "no", "up", "as",
                "at", "by", "on", "in", "of", "to", "it", "he", "we", "my", "me"}


def _score(text):
    low = text.lower()
    s = 0.0
    for i in range(len(low) - 1):
        s += BIGRAMS.get(low[i:i + 2], -1.2)
    for i in range(len(low) - 2):
        s += TRIGRAMS.get(low[i:i + 3], 0)
    words = re.findall(r"[a-z]+", low)
    for w in words:
        if w in COMMON_WORDS:
            s += 3.0
    # 单字母词必须是 a / i
    for w in re.findall(r"\b[a-z]\b", low):
        s += 2.0 if w in ("a", "i") else -3.0
    return s


def cmd_subst(a):
    """单表替换：模拟退火 + bigram/整词混合评分。

    为什么用退火而不是纯爬山：纯爬山只接受改进，26! 空间里几乎必然卡在局部最优
    （实测 rot13 的样例都会卡住）。退火允许小概率接受变差的解，才能跨过山谷。
    """
    raw = a.text
    letters = sorted({c for c in raw.upper() if c.isalpha()})
    if not letters:
        print("[-] 没有字母")
        return 2
    if len(raw) < 40:
        print("[!] 文本仅 %d 字符，样本偏少，结果需人工判断" % len(raw))

    up = raw.upper()
    n = max(1, len(up))

    def sc(mp):
        t = up.translate(str.maketrans(mp))
        return _score(t)

    rng = random.Random(a.seed)
    base = string.ascii_uppercase
    filler = [c for c in base if c not in letters]
    best_global, best_map = None, None

    for _ in range(a.restarts):
        pool = letters + filler
        rng.shuffle(pool)
        mp = dict(zip(letters, pool[:len(letters)]))
        # 起点用频率对齐：密文最高频字母先当 E，比纯随机收敛快得多
        from collections import Counter
        freq = [c for c, _ in Counter(c for c in up if c.isalpha()).most_common()]
        order = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
        mp = {}
        for i, c in enumerate(freq):
            if i < len(order):
                mp[c] = order[i]
        for c in letters:
            mp.setdefault(c, c)
        cur = sc(mp)
        for step in range(a.steps):
            t = 8.0 * (1 - step / a.steps) + 0.1
            a1, a2 = rng.sample(letters, 2) if len(letters) > 1 else (letters[0], letters[0])
            mp[a1], mp[a2] = mp[a2], mp[a1]
            new = sc(mp)
            if new >= cur or rng.random() < math.exp((new - cur) / t):
                cur = new
            else:
                mp[a1], mp[a2] = mp[a2], mp[a1]
        if best_global is None or cur > best_global:
            best_global, best_map = cur, dict(mp)

    out = up.translate(str.maketrans(best_map))
    print("[*] score/char=%.3f\n[+] %s" % (best_global, out))
    low = out.lower()
    hits = [w for w in re.findall(r"[a-z]+", low) if w in COMMON_WORDS]
    print("[*] 命中常用词 %d 个: %s" % (len(hits), " ".join(hits[:12])))
    if not hits:
        print("[!] 一个常用词都没命中 —— 可能不是单表替换，或文本太短")
    f = flag_of(low)
    if f:
        print("[+] FLAG: %s" % f)
    return 0


def main():
    ap = argparse.ArgumentParser(description="古典/编码/弱哈希链式求解")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("morse"); p.add_argument("text"); p.add_argument("--hex-chain", action="store_true", dest="hex_chain"); p.set_defaults(fn=cmd_morse)
    p = sub.add_parser("xor"); p.add_argument("--cipher", required=True); p.add_argument("--key"); p.add_argument("--xor-with", dest="xor_with"); p.set_defaults(fn=cmd_xor)
    p = sub.add_parser("md5mask")
    p.add_argument("--hash", required=True, help="残缺 MD5，未知位用 ? ")
    p.add_argument("--template", help="明文模板，? 处枚举，如 'flag{???}'")
    p.add_argument("--prefix", default="")
    p.add_argument("--length", type=int, default=3)
    p.add_argument("--charset", default="A-Z")
    p.set_defaults(fn=cmd_md5mask)
    p = sub.add_parser("rabbit"); p.add_argument("cipher"); p.add_argument("--password"); p.set_defaults(fn=cmd_rabbit)
    p = sub.add_parser("ic"); p.add_argument("text"); p.set_defaults(fn=cmd_ic)
    p = sub.add_parser("subst"); p.add_argument("text"); p.add_argument("--restarts", type=int, default=12); p.add_argument("--steps", type=int, default=3000); p.add_argument("--seed", type=int, default=0); p.set_defaults(fn=cmd_subst)

    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
