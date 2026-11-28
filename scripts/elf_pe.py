#!/usr/bin/env python3
# elf_pe.py - ELF / PE 二进制静态解析 (纯 stdlib, 无需 objdump/readelf)
#
# 提供: magic 识别, ELF 头/节区/段/符号, PE 头/节区/导入表, 以及 strings 提取。
# 适合 CTF 逆向/取证中快速摸清二进制结构。
#
# 合规: 仅用于本人授权部署/参与的 CTF 题目与已授权 SRC。未授权目标禁止使用。
import argparse
import json
import os
import re
import struct
import sys

try:
    import crypto_common as C
except ImportError:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "ctf_crypto"))
    import crypto_common as C


def strings(data, minlen=4):
    """提取可读 ASCII/UTF-8 连续字符串。"""
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data):
        out.append(m.group(0).decode("latin1"))
    for m in re.finditer(rb"(?:[\xc2-\xdf][\x80-\xbf]|\xe0[\xa0-\xbf][\x80-\xbf]){%d,}" % minlen, data):
        try:
            out.append(m.group(0).decode("utf-8"))
        except Exception:
            pass
    return out


def is_elf(data):
    return data[:4] == b"\x7fELF"


def is_pe(data):
    return data[:2] == b"MZ"


# ---------------- ELF ----------------

ELF_MACHINE = {
    0x3E: "x86-64", 0xB7: "aarch64", 0x28: "ARM", 0x03: "x86",
    0x08: "MIPS", 0x16: "S390", 0xF3: "RISC-V",
}
ELF_ET = {0x01: "REL", 0x02: "EXEC", 0x03: "DYN", 0x04: "CORE"}


def _elf_read_str(tab, off):
    end = tab.find(b"\x00", off)
    return tab[off:end].decode("latin1", "replace")


def parse_elf(path):
    with open(path, "rb") as f:
        data = f.read()
    if not is_elf(data):
        return None
    ei_class = data[4]           # 1=32bit, 2=64bit
    ei_data = data[5]             # 1=LE, 2=BE
    en = "<" if ei_data == 1 else ">"
    is64 = (ei_class == 2)
    info = {"type": "ELF", "class": 64 if is64 else 32, "endian": "little" if ei_data == 1 else "big"}
    if is64:
        (e_type, e_machine, e_version, e_entry, e_phoff, e_shoff,
         e_flags, e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum,
         e_shstrndx) = struct.unpack(en + "HHIQQQIHHHHHH", data[16:16 + 48])
    else:
        (e_type, e_machine, e_version, e_entry, e_phoff, e_shoff,
         e_flags, e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum,
         e_shstrndx) = struct.unpack(en + "HHIIIIIHHHHHH", data[16:16 + 36])
    info["entry"] = hex(e_entry)
    info["machine"] = ELF_MACHINE.get(e_machine, f"0x{e_machine:x}")
    info["elf_type"] = ELF_ET.get(e_type, f"0x{e_type:x}")

    # 节区
    sections = []
    if e_shoff and e_shnum:
        shstr = b""
        for i in range(e_shnum):
            off = e_shoff + i * e_shentsize
            if is64:
                (sh_name, sh_type, sh_flags, sh_addr, sh_offset, sh_size,
                 sh_link, sh_info, sh_addralign, sh_entsize) = struct.unpack(
                    en + "IIQQQQIIQQ", data[off:off + 64])
            else:
                (sh_name, sh_type, sh_flags, sh_addr, sh_offset, sh_size,
                 sh_link, sh_info, sh_addralign, sh_entsize) = struct.unpack(
                    en + "IIIIIIIIII", data[off:off + 40])
            sections.append({"name_off": sh_name, "type": sh_type,
                             "addr": sh_addr, "offset": sh_offset, "size": sh_size,
                             "link": sh_link, "entsize": sh_entsize})
        # 读取节名字符串表
        if 0 <= e_shstrndx < len(sections):
            strsec = sections[e_shstrndx]
            shstr = data[strsec["offset"]:strsec["offset"] + strsec["size"]]
            for s in sections:
                s["name"] = _elf_read_str(shstr, s["name_off"])
    info["sections"] = sections

    # 段 (program headers)
    segs = []
    for i in range(e_phnum):
        off = e_phoff + i * e_phentsize
        if is64:
            (p_type, p_flags, p_offset, p_vaddr, p_paddr,
             p_filesz, p_memsz, p_align) = struct.unpack(en + "IIQQQQQQ", data[off:off + 56])
        else:
            (p_type, p_offset, p_vaddr, p_paddr,
             p_filesz, p_memsz, p_flags, p_align) = struct.unpack(en + "IIIIIIII", data[off:off + 32])
        segs.append({"type": p_type, "offset": p_offset, "vaddr": hex(p_vaddr),
                     "filesz": p_filesz, "memsz": p_memsz, "flags": p_flags})
    info["segments"] = segs

    # 符号表 (.symtab)
    syms = []
    for s in sections:
        if s.get("name") == ".symtab" and s["link"] < len(sections):
            strs = sections[s["link"]]
            stab = data[s["offset"]:s["offset"] + s["size"]]
            strdata = data[strs["offset"]:strs["offset"] + strs["size"]]
            entsize = s["entsize"] or (24 if is64 else 16)
            cnt = s["size"] // entsize
            for k in range(cnt):
                base = k * entsize
                if is64:
                    (st_name, st_info, st_other, st_shndx,
                     st_value, st_size) = struct.unpack(en + "IBBHQQ", stab[base:base + 24])
                else:
                    (st_name, st_value, st_size, st_info,
                     st_other, st_shndx) = struct.unpack(en + "IIIBBH", stab[base:base + 16])
                nm = _elf_read_str(strdata, st_name)
                if nm:
                    syms.append({"name": nm, "value": hex(st_value), "size": st_size})
    info["symbols"] = syms
    return info


# ---------------- PE ----------------

PE_MACHINE = {0x14C: "x86", 0x8664: "x86-64", 0x1C0: "ARM", 0xAA64: "ARM64",
              0x200: "Intel Itanium", 0x9041: "MIPS"}


def parse_pe(path):
    with open(path, "rb") as f:
        data = f.read()
    if not is_pe(data):
        return None
    e_lfanew = struct.unpack("<I", data[0x3C:0x40])[0]
    if data[e_lfanew:e_lfanew + 4] != b"PE\x00\x00":
        return None
    info = {"type": "PE", "e_lfanew": e_lfanew}
    coff = e_lfanew + 4
    (machine, num_sections, ts, ptr_sym, num_sym, opt_size,
     characteristics) = struct.unpack("<HHIIIHH", data[coff:coff + 20])
    info["machine"] = PE_MACHINE.get(machine, f"0x{machine:x}")
    info["num_sections"] = num_sections
    # 可选头 (仅取关键字段)
    opt = coff + 20
    magic = struct.unpack("<H", data[opt:opt + 2])[0]
    info["pe_type"] = "PE32+" if magic == 0x20B else "PE32"
    if magic == 0x20B:
        info["entry"] = hex(struct.unpack("<I", data[opt + 16:opt + 20])[0])
        info["image_base"] = hex(struct.unpack("<Q", data[opt + 24:opt + 32])[0])
    else:
        info["entry"] = hex(struct.unpack("<I", data[opt + 16:opt + 20])[0])
        info["image_base"] = hex(struct.unpack("<I", data[opt + 28:opt + 32])[0])
    # 节区 (可选头之后)
    opt_size_val = struct.unpack("<H", data[opt + 16:opt + 18])[0] if magic == 0x10B else struct.unpack("<H", data[opt + 20:opt + 22])[0]
    sections = []
    p = opt + opt_size_val
    for i in range(num_sections):
        sh = data[p:p + 40]
        if len(sh) < 40:
            break
        name = sh[0:8].split(b"\x00")[0].decode("latin1", "replace")
        (vsize, vaddr, rawsize, rawoff, reloc, lnk, chksum,
         nreloc, nlnk) = struct.unpack("<IIIIIIHHI", sh[8:32])
        sections.append({"name": name, "vaddr": hex(vaddr), "vsize": vsize,
                         "raw_off": rawoff, "raw_size": rawsize})
        p += 40
    info["sections"] = sections
    # 导入表 (DataDirectory[1])
    imports = []
    if magic in (0x10B, 0x20B):
        dd_off = (opt + 96) if magic == 0x10B else (opt + 112)
        imp_rva, imp_size = struct.unpack("<II", data[dd_off:dd_off + 8])
        if imp_rva and imp_size:
            # 在节区内定位 RVA 对应的原始偏移
            raw = None
            for s in sections:
                va = int(s["vaddr"], 16)
                if s["vsize"] and va <= imp_rva < va + s["vsize"]:
                    raw = s["raw_off"] + (imp_rva - va)
                    break
            if raw is not None:
                i = 0
                while i < imp_size:
                    ent = data[raw + i:raw + i + 20]
                    if len(ent) < 20:
                        break
                    (lookup, _, _, dll_name_rva, _) = struct.unpack("<IIIII", ent)
                    if lookup == 0 and dll_name_rva == 0:
                        break
                    if dll_name_rva:
                        dpos = None
                        for s in sections:
                            va = int(s["vaddr"], 16)
                            if s["vsize"] and va <= dll_name_rva < va + s["vsize"]:
                                dpos = s["raw_off"] + (dll_name_rva - va)
                                break
                        if dpos is not None:
                            dll = data[dpos:data.index(b"\x00", dpos)]
                            imports.append(dll.decode("latin1", "replace"))
                    i += 20
    info["imports"] = imports
    return info


def run(path, minlen=4, with_strings=False, json_out=False):
    with open(path, "rb") as f:
        data = f.read()
    if is_elf(data):
        info = parse_elf(path)
    elif is_pe(data):
        info = parse_pe(path)
    else:
        print("[x] 不是 ELF 也不是 PE 文件。")
        return None
    if json_out:
        print(json.dumps(info, indent=2))
        return info
    print(C.BANNER)
    print(f"[*] {info['type']}  {info.get('machine','')}  {info.get('class','') or ''}"
          f"{info.get('pe_type','')}  入口 {info.get('entry','')}")
    secs = info.get("sections", [])
    print(f"[*] 节区 ({len(secs)}):")
    for s in secs[:40]:
        nm = s.get("name", "?")
        print(f"    {nm:16} off={s.get('offset', s.get('raw_off','?'))}  "
              f"size={s.get('size', s.get('raw_size','?'))}  addr={s.get('addr', s.get('vaddr','?'))}")
    if info.get("symbols"):
        print(f"[*] 符号 ({len(info['symbols'])}):")
        for s in info["symbols"][:40]:
            print(f"    {s['value']:18} {s['name']}")
    if info.get("imports"):
        print(f"[*] 导入 ({len(info['imports'])}): {', '.join(info['imports'][:20])}")
    if with_strings:
        strs = strings(data, minlen)
        print(f"[*] 字符串 ({len(strs)}):")
        for s in strs[:60]:
            print(f"    {s}")
    return info


def main():
    ap = argparse.ArgumentParser(description="ELF/PE 二进制静态解析")
    ap.add_argument("path")
    ap.add_argument("--minlen", type=int, default=4)
    ap.add_argument("--strings", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    run(args.path, minlen=args.minlen, with_strings=args.strings, json_out=args.json)


if __name__ == "__main__":
    main()
