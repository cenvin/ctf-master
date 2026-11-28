#!/usr/bin/env python3
# rop_helper.py - 从 objdump 反汇编文本中挖掘 ROP  gadgets (纯 stdlib)
#
# 输入: `objdump -d <bin>` 的原始文本 (或任意反汇编行)。正则提取常见可用 gadget:
#   ret / syscall; ret / pop reg; ret / leave; ret / add reg,reg; ret 等。
# 也可对 libc dump 做 one_gadget 风格启发式 (找 execve("/bin/sh") 前后约束)。
#
# 合规: 仅用于本人授权部署/参与的 CTF 题目与已授权 SRC。未授权目标禁止使用。
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import crypto_common as C
except ImportError:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "ctf_crypto"))
    import crypto_common as C

# 每行的典型形式: "  401000:	48 83 ec 08 	sub    rsp,0x8"
LINE_RE = re.compile(r"^\s*([0-9a-f]+):\s*(?:[0-9a-f ]+\t)?(.*)$")
RET = re.compile(r"\bret\b")
SYSCALL = re.compile(r"\bsyscall\b")
INT80 = re.compile(r"\bint\s+\$?0x80\b")
LEAVE = re.compile(r"\bleave\b")
POP_RE = re.compile(r"\bpop\s+(%?[a-z0-9]+)")


def parse(dump):
    """返回 [(addr_hex, mnemonic_line), ...]"""
    out = []
    for line in dump.splitlines():
        m = LINE_RE.match(line)
        if not m:
            continue
        addr, asm = m.group(1), m.group(2).strip()
        if not asm:
            continue
        out.append((addr, asm))
    return out


def find_gadgets(dump, kinds=None):
    """在反汇编文本中扫 gadget。kinds 可选子集: ret/pop/syscall/leave/int80。"""
    instrs = parse(dump)
    gadgets = {"ret": [], "pop": [], "syscall": [], "leave": [], "int80": []}
    n = len(instrs)
    for i, (addr, asm) in enumerate(instrs):
        low = asm.lower()
        if RET.search(asm):
            gadgets["ret"].append((addr, asm))
        if SYSCALL.search(asm):
            gadgets["syscall"].append((addr, asm))
        if INT80.search(asm):
            gadgets["int80"].append((addr, asm))
        if LEAVE.search(asm):
            gadgets["leave"].append((addr, asm))
        mp = POP_RE.search(asm)
        if mp:
            gadgets["pop"].append((addr, asm, mp.group(1)))
        # 复合: pop reg; ret  (相邻两行)
        if i + 1 < n:
            naddr, nasm = instrs[i + 1]
            if POP_RE.search(asm) and RET.search(nasm):
                gadgets.setdefault("pop_ret", []).append(
                    (addr, asm + " ; " + nasm.strip()))
            if (SYSCALL.search(asm) or INT80.search(asm)) and RET.search(nasm):
                gadgets.setdefault("sys_ret", []).append(
                    (addr, asm + " ; " + nasm.strip()))
            if LEAVE.search(asm) and RET.search(nasm):
                gadgets.setdefault("leave_ret", []).append(
                    (addr, asm + " ; " + nasm.strip()))
    if kinds:
        gadgets = {k: v for k, v in gadgets.items() if k in kinds}
    return gadgets


def one_gadget_hints(dump):
    """libc 启发式: 找 'mov rdi, ...' 附近出现 '/bin/sh' 或 execve 的片段地址。"""
    hints = []
    for m in re.finditer(r"([0-9a-f]+):\s*([^\n]*?/bin/sh[^\n]*)", dump):
        hints.append((m.group(1), "binsh-ref: " + m.group(2).strip()[:80]))
    for m in re.finditer(r"([0-9a-f]+):\s*([^\n]*\bexecve[^\n]*)", dump):
        hints.append((m.group(1), "execve: " + m.group(2).strip()[:80]))
    return hints


def run(path, kinds=None, one=False, with_binsh=False):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        dump = f.read()
    print(C.BANNER)
    g = find_gadgets(dump, kinds)
    for k, v in g.items():
        print(f"[*] {k}: {len(v)} 个")
        for item in v[:30]:
            print("    " + (item[0] + ": " + item[1]) if len(item) == 2
                  else (item[0] + ": " + item[1]))
    if one or with_binsh:
        hints = one_gadget_hints(dump) if one else []
        if with_binsh:
            hints += [h for h in one_gadget_hints(dump) if "binsh" in h[1]]
        if hints:
            print(f"[*] one_gadget 启发式命中 {len(hints)}:")
            for addr, desc in hints[:30]:
                print(f"    {addr}: {desc}")


def main():
    ap = argparse.ArgumentParser(description="ROP gadget 挖掘 (objdump 文本)")
    ap.add_argument("path", help="objdump -d 反汇编文本文件")
    ap.add_argument("--kinds", help="只输出指定类型, 逗号分隔: ret,pop,syscall,leave,int80")
    ap.add_argument("--one", action="store_true", help="one_gadget 风格启发式")
    ap.add_argument("--binsh", action="store_true", help="仅列出含 /bin/sh 的片段")
    args = ap.parse_args()
    kinds = args.kinds.split(",") if args.kinds else None
    run(args.path, kinds=kinds, one=args.one, with_binsh=args.binsh)


if __name__ == "__main__":
    main()
