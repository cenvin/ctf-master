#!/usr/bin/env python3
# crypto_common.py - CTF crypto 公共: flag 检测 / 统一输出 / 命中即退出
# 合规: 仅用于本人授权 CTF / 已授权 SRC。未授权目标禁止使用。
import os
import re
import sys

BANNER = "[!] 仅用于本人授权部署/参与的 CTF 题目与已授权 SRC。未授权目标禁止使用。"

# flag 形态(前缀无关, 大小写不限):
#   1) word{...}                       —— 花括号形态, 返回整体 (含花括号)
#   2) 关键词+( [ < 包裹                —— 返回括号内内容
#   3) 关键词+分隔符(:=>-)               —— 返回分隔符后内容
# 用三个独立正则 + finditer, 各自取 group(0); 花括号体排除 {} 自身, 避免越过 } 或返回残缺。
_RE_BRACES = re.compile(
    rb"[A-Za-z0-9_]{2,24}\{[^\x00-\x1f\x7f{}]{4,300}\}", re.IGNORECASE)
_RE_BRACKET = re.compile(
    rb"(?:flag|ctf|key|secret|token|answer|pass|pwd|code)"
    rb"[\[\(\<][^\x00-\x1f\x7f\[\(\<\)\]\>\}]{3,200}[\]\)\>]", re.IGNORECASE)
_RE_SEP = re.compile(
    rb"(?:flag|ctf|key|secret|token|answer|pass|pwd|code)"
    rb"(?:[:=]|->)+[^\x00-\x1f\x7f]{3,200}", re.IGNORECASE)


def find_flags(data):
    """从 bytes/str 提取所有 flag 候选 (去重, 保持顺序)。"""
    if isinstance(data, str):
        data = data.encode("utf-8", "replace")
    out = []
    for pat in (_RE_BRACES, _RE_BRACKET, _RE_SEP):
        for m in pat.finditer(data):
            g = m.group(0)
            if g and g not in out:
                out.append(g)
    return out


def report_and_exit(flags, source=""):
    """命中 flag 统一打印 >>> flag 并立即退出 (与 web_core 一致)。"""
    if not flags:
        return
    tag = f" ({source})" if source else ""
    sys.stdout.write("\n" + "=" * 60 + "\n")
    sys.stdout.write("[✓] 已提取到 flag, 立即结束。\n")
    for f in flags:
        try:
            s = f.decode("utf-8", "replace")
        except Exception:
            s = repr(f)
        sys.stdout.write(f"    >>> {s}{tag}\n")
    sys.stdout.write("=" * 60 + "\n")
    sys.stdout.flush()
    os._exit(0)


def to_text(data):
    if isinstance(data, bytes):
        return data.decode("utf-8", "replace")
    return data
