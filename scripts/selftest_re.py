#!/usr/bin/env python3
# ctf_re 离线自测: 合成 ELF/PE 头 + objdump 文本, 验证解析与 gadget 提取。
import os
import struct
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "ctf_crypto"))

import elf_pe as E
import rop_helper as R

fails = []


def check(name, ok, detail=""):
    print(("[PASS] " if ok else "[FAIL] ") + name + (f"  -> {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def make_min_elf64():
    head = b"\x7fELF" + bytes([2, 1, 1, 0]) + b"\x00" * 8
    head += struct.pack("<HHIQQQIHHHHHH", 2, 0x3E, 1, 0x401000, 0, 0, 0, 64, 0, 0, 0, 0, 0)
    return head + b"\x00" * 64


def make_min_pe():
    dos = bytearray(64)
    dos[0:2] = b"MZ"
    struct.pack_into("<I", dos, 0x3C, 64)
    pe = b"PE\x00\x00" + struct.pack("<HHIIIHH", 0x8664, 0, 0, 0, 0, 0, 0)
    return bytes(dos) + pe + b"\x00" * 32


def main():
    tmp = tempfile.mkdtemp(prefix="ctf_re_test_")
    print(f"[*] 自测临时目录: {tmp}\n")

    # 1) strings 提取 flag
    blob = b"padding flag{re_strings_test} more data \x00\xff user=admin"
    strs = E.strings(blob, 4)
    check("elf_pe.strings: 命中 flag", any("flag{re_strings_test}" in s for s in strs),
          str(strs[:3]))

    # 2) ELF 解析 (最小头)
    elf_path = os.path.join(tmp, "t.elf")
    with open(elf_path, "wb") as f:
        f.write(make_min_elf64())
    info = E.parse_elf(elf_path)
    check("elf_pe.parse_elf: 返回结构", info is not None and info["type"] == "ELF",
          str(info.get("machine") if info else None))
    check("elf_pe.parse_elf: 机器类型 x86-64", info and info.get("machine") == "x86-64",
          str(info.get("machine") if info else None))

    # 3) PE 解析 (最小头)
    pe_path = os.path.join(tmp, "t.exe")
    with open(pe_path, "wb") as f:
        f.write(make_min_pe())
    pinfo = E.parse_pe(pe_path)
    check("elf_pe.parse_pe: 返回结构", pinfo is not None and pinfo["type"] == "PE",
          str(pinfo.get("machine") if pinfo else None))

    # 4) magic 识别
    check("elf_pe.is_elf", E.is_elf(b"\x7fELFxxxx") is True)
    check("elf_pe.is_pe", E.is_pe(b"MZxxxx") is True)

    # 5) rop_helper gadget 提取
    dump = """
  401000:	48 83 ec 08          	sub    rsp,0x8
  401004:	5f                   	pop    rdi
  401005:	c3                   	ret
  401006:	0f 05                	syscall
  401008:	c3                   	ret
  40100a:	c9                   	leave
  40100b:	c3                   	ret
  40100c:	48 8b 3d 00 00 00 00 	mov    rdi,QWORD PTR [rip+0x0]
"""
    g = R.find_gadgets(dump)
    addrs = {a for item in g.get("pop_ret", []) for a in [item[0]]}
    check("rop: 提取 pop rdi; ret",
          any("pop" in it[1] and "ret" in it[1] for it in g.get("pop_ret", [])),
          str([it[1] for it in g.get("pop_ret", [])][:2]))
    check("rop: 提取 syscall; ret", len(g.get("sys_ret", [])) >= 1,
          str([it[1] for it in g.get("sys_ret", [])][:2]))
    check("rop: 提取 leave; ret", len(g.get("leave_ret", [])) >= 1)
    check("rop: ret 计数", len(g.get("ret", [])) >= 3)

    print()
    if fails:
        print(f"[x] 失败 {len(fails)} 项: {fails}")
        sys.exit(1)
    print("[✓] ctf_re 全部自测通过")


if __name__ == "__main__":
    main()
