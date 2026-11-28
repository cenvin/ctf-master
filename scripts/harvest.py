#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""harvest.py - 把「做过的题」自动沉淀成技能库（cases + playbook + 版本号）

存在的理由：定时任务跑在**独立沙箱**，做完题就结束了，技能库一行没变 ——
「刷题」和「变强」断开了。本脚本是那条回路的落点：只要拿到结构化的做题记录，
一条命令就能把案例、模式条目、计数、版本号全部写完。

输入格式（JSONL，每行一题）：
  {"fid":"PCHAL-2026-5285","cat":"WEB","diff":"Easy","name":"BUU SQL COURSE 1",
   "signal":"id 参数回显变化","key":"id=0 union select 1,load_file('/flag')",
   "trap":"先爆 information_schema 白跑 6 个请求"}

用法：
  python3 harvest.py --from notes.jsonl              # 从文件
  python3 harvest.py --from notes.jsonl --dry-run    # 只看会写什么
  python3 harvest.py --text block.txt                # 从聊天战报里抽（行内用 | 分隔）
  python3 harvest.py --from notes.jsonl --merge      # 同方向合并成一篇（默认每题一篇）

去重：已沉淀过的 fid 记在 `.harvest_index.json`，重复导入自动跳过。
"""
import argparse
import json
import os
import re
import sys
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
CASES = os.path.join(SKILL, "cases")
PLAYBOOK = os.path.join(SKILL, "references", "playbook.md")
SKILLMD = os.path.join(SKILL, "SKILL.md")
INDEX = os.path.join(SKILL, ".harvest_index.json")

CAT_DIR = {"WEB": "web", "CRYPTO": "crypto", "MISC": "misc",
           "REVERSE": "re", "PWN": "pwn", "STEGO": "stego", "FORENSIC": "forensic"}


def load_index():
    if os.path.exists(INDEX):
        try:
            return json.load(open(INDEX, encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_index(d):
    json.dump(d, open(INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def slug(s, n=28):
    s = re.sub(r"[^\w\u4e00-\u9fa5]+", "-", s or "").strip("-")
    return s[:n] or "item"


def read_jsonl(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                print("[!] 跳过无法解析的行: %s" % line[:80])
    return out


def read_text(path):
    """吃「战报」：每行 `fid|分类|难度|题名|信号|突破口|陷阱`（后 3 项可缺）。"""
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip().strip("-*` ")
            if line.count("|") < 3:
                continue
            parts = [p.strip() for p in line.split("|")]
            while len(parts) < 7:
                parts.append("")
            out.append({"fid": parts[0], "cat": parts[1].upper(), "diff": parts[2],
                        "name": parts[3], "signal": parts[4],
                        "key": parts[5], "trap": parts[6]})
    return out


def case_md(it, today):
    cat = CAT_DIR.get(it.get("cat", "").upper(), "misc")
    name = it.get("name") or it.get("fid")
    return """# {today} {cat} · {name}

## 题目

- 来源：{fid}（{diff}）
- 题型：{cat}

## 信号

{signal}

## 突破口

{key}

## 弯路 / 陷阱

{trap}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
""".format(today=today, cat=cat.upper(), name=name, fid=it.get("fid", ""),
           diff=it.get("diff", ""), signal=(it.get("signal") or "（未记录）"),
           key=(it.get("key") or "（未记录）"), trap=(it.get("trap") or "（未记录）"))


def playbook_entry(it):
    cat = it.get("cat", "MISC").upper()
    name = it.get("name") or it.get("fid")
    return """### {name} · {cat}
- 信号：{signal}
- 推理链：（待补：信号 → 考点假设 → 为什么是它）
- 突破口：{key}
- 反例 / 陷阱：{trap}
- 来源：{src}
- 置信度：初见 1 次

""".format(name=name, cat=cat, signal=(it.get("signal") or "（未记录）"),
           key=(it.get("key") or "（未记录）"), trap=(it.get("trap") or "（未记录）"),
           src="harvest 自动导入 %s" % it.get("fid", ""))


def main():
    ap = argparse.ArgumentParser(description="把做题记录沉淀进技能库")
    ap.add_argument("--from", dest="src", help="notes.jsonl 路径")
    ap.add_argument("--text", help="战报文本（行内 | 分隔）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default=datetime.date.today().strftime("%Y%m%d"))
    a = ap.parse_args()

    if not a.src and not a.text:
        ap.print_help()
        return 1
    items = read_jsonl(a.src) if a.src else read_text(a.text)
    if not items:
        print("[-] 没读到任何记录。检查 JSONL 每行是否为合法 JSON")
        return 2

    idx = load_index()
    new = [it for it in items if it.get("fid") and it["fid"] not in idx]
    dup = len(items) - len(new)
    print("[*] 读到 %d 条，新增 %d 条，已存在跳过 %d 条" % (len(items), len(new), dup))
    if not new:
        return 0

    written_cases = []
    for it in new:
        cat = CAT_DIR.get(it.get("cat", "").upper(), "misc")
        fn = "%s-%s-auto-%s.md" % (a.date, cat, slug(it.get("name") or it["fid"], 20))
        path = os.path.join(CASES, fn)
        n = 2
        while os.path.exists(path):
            path = os.path.join(CASES, fn[:-3] + "-%d.md" % n)
            n += 1
        if not a.dry_run:
            open(path, "w", encoding="utf-8").write(case_md(it, a.date))
        written_cases.append(os.path.basename(path))

    # playbook：插到「## 待填充槽位」之前
    pb = open(PLAYBOOK, encoding="utf-8").read()
    block = "## 自动导入（%s）\n\n" % a.date + "".join(playbook_entry(it) for it in new)
    if "## 待填充槽位" in pb:
        pb = pb.replace("## 待填充槽位", block + "## 待填充槽位", 1)
    else:
        pb = pb.rstrip() + "\n\n" + block
    n_entries = len([x for x in re.findall(r"^### .+$", pb, re.M) if "<模式名>" not in x])
    pb = re.sub(r"## 已沉淀（\d+ 条）", "## 已沉淀（%d 条）" % n_entries, pb)
    if not a.dry_run:
        open(PLAYBOOK, "w", encoding="utf-8").write(pb)

    # SKILL.md：版本号 patch+1，更新计数
    sm = open(SKILLMD, encoding="utf-8").read()
    m = re.search(r"version: (\d+)\.(\d+)\.(\d+)", sm)
    if m:
        v = "%s.%s.%d" % (m.group(1), m.group(2), int(m.group(3)) + 1)
        sm = sm.replace(m.group(0), "version: " + v, 1)
    else:
        v = "?"
    n_cases = len([f for f in os.listdir(CASES) if f.endswith(".md")])
    sm = re.sub(r"playbook 已有 \d+ 条", "playbook 已有 %d 条" % n_entries, sm)
    if not a.dry_run:
        open(SKILLMD, "w", encoding="utf-8").write(sm)

    if not a.dry_run:
        for it in new:
            idx[it["fid"]] = {"name": it.get("name"), "date": a.date}
        save_index(idx)

    print("[+] cases 新增 %d 篇（共 %d）" % (len(written_cases), n_cases))
    for f in written_cases:
        print("    cases/%s" % f)
    print("[+] playbook 新增 %d 条（共 %d）" % (len(new), n_entries))
    print("[+] SKILL.md version -> %s" % v)
    if a.dry_run:
        print("[*] --dry-run：以上均未落盘")
    else:
        print("[*] 提醒：自动条目只有「信号/突破口/陷阱」，推理链仍需人工补 —— "
              "这部分不能自动化，也不该自动化")
    return 0


if __name__ == "__main__":
    sys.exit(main())
