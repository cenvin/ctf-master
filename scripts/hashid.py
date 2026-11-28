#!/usr/bin/env python3
# hashid.py - 哈希类型识别 (纯 stdlib)
# 按长度 / 字符集 / 前缀 判断常见哈希: MD5/SHA1/SHA2/SHA3/Bcrypt/MD5-crypt/SHA-crypt/
#                     NTLM/MySQL/CRC32/LM/Scrypt/Argon2 等
import re
import sys

# (名称, 长度(hex字符数 或 固定字符数), 校验函数) —— 校验函数接收原始字符串
RULES = []


def _hex(s):
    return bool(re.fullmatch(r"[0-9a-fA-F]+", s))


def _b64url(s):
    return bool(re.fullmatch(r"[A-Za-z0-9+/=]+", s))


def rule(name, length, test=None, notes=""):
    RULES.append((name, length, test, notes))


rule("MD5", 32, _hex, "128-bit, 32 hex")
rule("MD4", 32, _hex, "与 MD5 同长度, 需结合上下文")
rule("NTLM", 32, _hex, "128-bit, 32 hex (与 MD5 长度相同)")
rule("LM", 32, _hex, "LAN Manager, 32 hex")
rule("RIPEMD-128", 32, _hex)
rule("SHA-1", 40, _hex, "160-bit, 40 hex")
rule("RIPEMD-160", 40, _hex)
rule("SHA-224", 56, _hex)
rule("SHA3-224", 56, _hex)
rule("SHA-256", 64, _hex, "256-bit, 64 hex")
rule("SHA3-256", 64, _hex)
rule("SHA-384", 96, _hex)
rule("SHA3-384", 96, _hex)
rule("SHA-512", 128, _hex, "512-bit, 128 hex")
rule("SHA3-512", 128, _hex)
rule("Whirlpool", 128, _hex)
rule("CRC32", 8, _hex, "8 hex (可能无前缀)")
rule("MySQL323", 16, _hex, "老 MySQL, 16 hex")
rule("MySQL5+", 40, lambda s: s.startswith("*") and _hex(s[1:]), "* + 40 hex")


def identify(s):
    s = s.strip()
    res = []
    # 前缀型
    if s.startswith("$"):
        if re.match(r"^\$1\$", s) or s.startswith("$md5$"):
            res.append(("MD5-crypt", "$1$ 前缀"))
        elif re.match(r"^\$5\$", s):
            res.append(("SHA-256-crypt", "$5$ 前缀"))
        elif re.match(r"^\$6\$", s):
            res.append(("SHA-512-crypt", "$6$ 前缀"))
        elif re.match(r"^\$2[aby]\$", s):
            res.append(("Bcrypt", "$2a$/2b$/2y$ 前缀, 通常 60 字符"))
        elif re.match(r"^\$argon2", s):
            res.append(("Argon2", "$argon2i$/d$/id$ 前缀"))
        elif re.match(r"^\$scrypt\$", s):
            res.append(("Scrypt", "$scrypt$ 前缀"))
        elif re.match(r"^\$pbkdf2", s):
            res.append(("PBKDF2", "$pbkdf2$ 前缀"))
        else:
            res.append(("未知 $ 前缀哈希", s[:20]))
        return res
    # 长度型
    for name, length, test, notes in RULES:
        if len(s) == length and (test is None or test(s)):
            res.append((name, notes or "长度匹配"))
    if not res:
        res.append(("未知哈希", f"长度 {len(s)} 不匹配常见规则"))
    return res


def run(s):
    print(f"[*] 哈希识别: {s!r}")
    for name, notes in identify(s):
        print(f"    -> {name}  ({notes})")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python hashid.py <hash_string>")
        sys.exit(1)
    run(sys.argv[1])
