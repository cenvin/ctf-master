#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ctf2_runner.py —— CTF2 无人值守执行器（v3）

定位：不是解题工具，是「批量刷题时把技能库用起来、把每一题都记下来」的脚手架。
依赖环境变量 CTF2_TOKEN（不在本文件里存 token）。
命令：next / read / start / submit / done --note "信号|突破口|陷阱" / clock / stat / sync / wrap / pack
  done --note  每题写一行 ~/ctf/harvest.jsonl
  sync         每 5 题增量回写（异常退出也不丢）
  wrap         收尾回写技能库（cases + playbook + 版本号）
  pack         重新打包技能库并覆盖资料库里的包
"""

# CTF2 刷题执行器 v3：next/read/start/submit/done/stat/clock/sync/wrap/pack
# v3 = v2 的闭环补齐：
#   done --note  每题写一行 harvest.jsonl
#   sync         每 5 题增量回写（异常退出也不丢）
#   wrap         sync + 战报（收尾）
#   pack         重新打包技能库并覆盖资料库里的包
# 设计原则不变：每条命令输出都短（<800 字符），wrap/pack 是唯一允许稍长的命令。
import json, os, re, sys, time, urllib.request, urllib.parse, subprocess

TOK = os.environ.get("CTF2_TOKEN", "").strip()
API = "https://ctf2.dasctf.com/api/open/v1/user"
HOME = os.path.expanduser("~")
STATE = os.path.join(HOME, "ctf", "state.json")
NOTES = os.path.join(HOME, "ctf", "harvest.jsonl")
TARGET = 20
BUDGET = 1560  # 秒；任务硬超时 1800，留 4 分钟收尾
LIB = os.path.join(HOME, ".codebuddy", "skills", "library")
NODE = "m8HikPOsHs1NGa4ppg6FWq"  # 资料库里的技能包 node（覆盖用）
SKILL_CANDIDATES = [os.path.join(HOME, ".codebuddy", "skills", "ctf实战高手"),
                    "/workspace/ctf实战高手"]
INBOX = "/workspace/_harvest"          # 经验包投递箱（技能库同级）

if not TOK:
    sys.exit("ERROR: 缺 CTF2_TOKEN")


def call(m, p, d=None, q=None):
    u = API + p + ("?" + urllib.parse.urlencode(q) if q else "")
    b = json.dumps(d).encode() if d is not None else None
    r = urllib.request.Request(u, data=b, method=m)
    r.add_header("Authorization", "Bearer " + TOK)
    r.add_header("Accept", "application/json")
    if b:
        r.add_header("Content-Type", "application/json")
    for i in range(3):
        try:
            with urllib.request.urlopen(r, timeout=20) as x:
                return True, json.load(x), x.status
        except urllib.error.HTTPError as e:
            code, body = e.code, e.read().decode("utf-8", "replace")
            if code == 429 and i < 2:
                time.sleep(10 * (2 ** i))
                continue
            try:
                return False, json.loads(body), code
            except Exception:
                return False, {"raw": body[:200]}, code
        except Exception as e:
            return False, {"error": str(e)}, 0
    return False, {}, 0


def D(j):
    d = j.get("data") if isinstance(j, dict) else None
    return d if isinstance(d, dict) else {}


def find_skill():
    """技能库在哪：全局安装目录 → 共享卷 → None（隔离环境）。"""
    for p in SKILL_CANDIDATES:
        if os.path.isfile(os.path.join(p, "SKILL.md")):
            return p
    return None


def load():
    if os.path.exists(STATE):
        try:
            return json.load(open(STATE, encoding="utf-8"))
        except Exception:
            pass
    return {"start": time.time(), "queue": [], "i": 0, "done": [], "skip": []}


def save(s):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False)


def fill(s):
    if s["queue"]:
        return
    ok, j, code = call("GET", "/agent/next-challenges/", q={"limit": 100})
    if not ok:
        print("ERR fetch queue: %s %s" % (code, json.dumps(j, ensure_ascii=False)[:200]))
        sys.exit(2)
    rank = {"easy": 0, "medium": 1, "hard": 2}
    it = [x for x in (D(j).get("items") or []) if not x.get("is_solved")]
    it.sort(key=lambda x: (rank.get(str(x.get("difficulty", "")).lower(), 1),
                           str(x.get("category", ""))))
    s["queue"] = [{"fid": x.get("friendly_id"), "gid": x.get("practice_ground_id"),
                   "cid": x.get("id"), "name": x.get("name"),
                   "cat": x.get("category"), "diff": x.get("difficulty"),
                   "att": bool(x.get("has_attachments")), "env": bool(x.get("has_container"))}
                  for x in it]
    save(s)


def cur(s):
    while s["i"] < len(s["queue"]) and s["queue"][s["i"]]["fid"] in s["done"] + s["skip"]:
        s["i"] += 1
    return s["queue"][s["i"]] if s["i"] < len(s["queue"]) else None


def byfid(s, fid):
    for x in s["queue"]:
        if x["fid"] == fid:
            return x
    return {}


def cmd_next(s):
    fill(s)
    t = cur(s)
    if not t:
        print("QUEUE_EMPTY 题库已清空"); return 0
    n = len(s["done"])
    print("[%d/%d] %s %s %s" % (n, TARGET, t["cat"], t["diff"], t["name"]))
    print("fid=%s att=%d env=%d" % (t["fid"], t["att"], t["env"]))
    print("NEXT: python3 ~/ctf/run.py read %s %s" % (t["gid"], t["cid"]))
    return 0


def cmd_read(s, a):
    t = cur(s)
    ok, j, code = call("GET", "/practice/%s/challenges/%s/" % (a[0], a[1]))
    if not ok:
        print("ERR read %s %s" % (code, json.dumps(j, ensure_ascii=False)[:200])); return 2
    ch = D(j).get("challenge", D(j))
    print("## %s [%s/%s]" % (ch.get("name"), ch.get("category"), ch.get("difficulty")))
    print((ch.get("description") or "")[:900])
    fs = ch.get("files") or D(j).get("files") or []
    for f in fs:
        print("FILE: %s | %s" % (f.get("filename") or f.get("name") or "a.bin", f.get("url") or f.get("download_url")))
    if ch.get("has_container"):
        print("NEXT: python3 ~/ctf/run.py start %s %s -" % (a[0], a[1]))
    elif fs:
        print("NEXT: curl -sL -o ~/ctf/work/a '<上面的 FILE url>' ; cd ~/ctf/work && file a")
    else:
        print("NEXT: 直接分析题面，拿到 flag 后 submit")
    return 0


def cmd_start(s, a):
    g, cid, old = a[0], a[1], (a[2] if len(a) > 2 else "-")
    if old != "-":
        call("DELETE", "/practice/%s/challenges/%s/environment/" % (g, old))
        time.sleep(2)
    ok, j, code = call("POST", "/practice/%s/challenges/%s/environment/start/" % (g, cid), {})
    if not ok:
        print("ERR start %s %s" % (code, json.dumps(j, ensure_ascii=False)[:200])); return 2
    e = D(j).get("environment", D(j))
    for _ in range(20):
        if e.get("access_ready"):
            break
        time.sleep(3)
        ok2, j2, _ = call("GET", "/practice/%s/challenges/%s/environment/" % (g, cid))
        e = D(j2).get("environment", D(j2)) or e
    us = e.get("access_urls") or ([{"access_url": e["access_url"]}] if e.get("access_url") else [])
    print("ready=%s" % e.get("access_ready"))
    for u in us[:2]:
        print("URL: %s" % (u.get("access_url") if isinstance(u, dict) else u))
    return 0


def cmd_submit(s, a):
    g, cid, flag = a[0], a[1], a[2]
    ok, j, code = call("POST", "/practice/%s/challenges/%s/submit/" % (g, cid),
                       {"flag": flag, "confirmation": True})
    d = D(j)
    print("accepted=%s attempt=%s http=%s" % (d.get("accepted"), d.get("attempt"), code))
    if not ok:
        print(json.dumps(j, ensure_ascii=False)[:200])
    return 0


def note(it, status, raw):
    """把一题写成一行 JSONL。raw 形如「信号|突破口|陷阱」，缺项留空。"""
    p = [x.strip() for x in (raw or "").split("|")] + ["", "", ""]
    rec = {"fid": it.get("fid") or "", "cat": (it.get("cat") or "MISC").upper(),
           "diff": it.get("diff") or "", "name": it.get("name") or "",
           "signal": p[0][:180], "key": p[1][:180], "trap": p[2][:180],
           "status": status}
    os.makedirs(os.path.dirname(NOTES), exist_ok=True)
    with open(NOTES, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def cmd_done(s, a):
    fid = a[0]
    skip = "--skip" in a
    raw = ""
    if "--note" in a:
        k = a.index("--note")
        if k + 1 < len(a):
            raw = a[k + 1]
    (s["skip"] if skip else s["done"]).append(fid)
    it = byfid(s, fid)
    note(it, "skip" if skip else "solved", raw)
    save(s)
    n = len(s["done"])
    print("记录%s 今日 %d/%d" % ("跳过" if skip else "完成", n, TARGET))
    if n >= TARGET:
        print("TARGET_REACHED 收尾：python3 ~/ctf/run.py wrap"); return 0
    t = cur(s)
    if t:
        print("NEXT: python3 ~/ctf/run.py read %s %s" % (t["gid"], t["cid"]))
    return 0


def cmd_clock(s):
    left = int(BUDGET - (time.time() - s["start"]))
    print("left=%ds done=%d/%d" % (left, len(s["done"]), TARGET))
    return 0


def cmd_stat(s):
    print("done=%d skip=%d target=%d remain=%d" % (len(s["done"]), len(s["skip"]), TARGET, TARGET - len(s["done"])))
    return 0


def _notes_rows():
    rows = []
    if os.path.exists(NOTES):
        for ln in open(NOTES, encoding="utf-8"):
            ln = ln.strip()
            if not ln:
                continue
            try:
                rows.append(json.loads(ln))
            except Exception:
                pass
    return rows


def _sync_core(s):
    """把 harvest.jsonl 覆盖写到投递箱并导入技能库。返回 (ok, added, ver, msg)。"""
    rows = _notes_rows()
    if not rows:
        return False, 0, "", "NO_RECORDS"
    sk = find_skill()
    if not sk:
        return False, 0, "", "NO_SKILL_DIR"
    try:
        os.makedirs(INBOX, exist_ok=True)
        dst = os.path.join(INBOX, time.strftime("%Y%m%d") + ".jsonl")
        with open(dst, "w", encoding="utf-8") as f:       # 覆盖写，靠 harvest 的 fid 去重
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        p = subprocess.run(["bash", os.path.join(sk, "scripts", "auto_harvest.sh")],
                           capture_output=True, text=True, timeout=180)
        out = (p.stdout or "") + (p.stderr or "")
        ver = ""
        m = re_ver(out)
        if p.returncode == 0:
            return True, len(rows), (m or ver), "OK"
        return False, len(rows), m, out.strip().splitlines()[-1][:160] if out.strip() else "rc=%d" % p.returncode
    except Exception as e:
        return False, len(rows), "", "ERR %s" % str(e)[:120]


def re_ver(text):
    m = re.search(r"version=(\d+\.\d+\.\d+)", text)
    return m.group(1) if m else ""


def cmd_sync(s):
    """每 5 题调一次：增量回写，不依赖 wrap 能跑到。"""
    ok, n, ver, msg = _sync_core(s)
    if ok:
        print("SYNC ok rows=%d ver=%s" % (n, ver or "?"))
        return 0
    if msg == "NO_RECORDS":
        print("SYNC skip 本题还没 note")
        return 0
    if msg == "NO_SKILL_DIR":
        print("SYNC nostore 找不到技能库目录，经验暂存 ~/ctf/harvest.jsonl")
        return 0
    print("SYNC fail %s" % msg[:150])
    return 0


def cmd_wrap(s):
    ok, n, ver, msg = _sync_core(s)
    if ok:
        print("WRAP ok rows=%d ver=%s" % (n, ver or "?"))
    elif msg == "NO_RECORDS":
        print("WRAP norecords 没有记录（done 时忘了 --note？）")
    elif msg == "NO_SKILL_DIR":
        print("WRAP nostore 技能库不在本机，经验包如下（复制给主会话）：")
        for r in _notes_rows():
            print("|".join([r.get("fid", ""), r.get("cat", ""), r.get("diff", ""), r.get("name", "")[:24],
                            (r.get("signal") or "-")[:60], (r.get("key") or "-")[:80], (r.get("trap") or "-")[:60]]))
    else:
        print("WRAP fail %s" % msg[:150])
    print("NEXT pack")
    return 0


def cmd_pack(s):
    """重新打包技能库并覆盖资料库里的包；library 不可用则静默跳过。"""
    sk = find_skill()
    if not sk:
        print("PACK skip 无技能库目录")
        return 0
    upd = os.path.join(LIB, "drive", "upload_drive_file.py")
    if not os.path.exists(upd):
        print("PACK skip 本机没有 library 技能，包未回传")
        return 0
    try:
        txt = open(os.path.join(sk, "SKILL.md"), encoding="utf-8").read()
        m = re.search(r"version: (\S+)", txt)
        ver = m.group(1) if m else "x"
        zpath = "/tmp/ctf_skill_%s.zip" % ver
        import zipfile
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for base, dirs, fs in os.walk(sk):
                dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
                for fn in sorted(fs):
                    if fn.endswith(".pyc") or fn.startswith(".harvest_index"):
                        continue
                    full = os.path.join(base, fn)
                    z.write(full, os.path.join("ctf-master", os.path.relpath(full, sk)))
        p = subprocess.run([sys.executable, upd, zpath, "--file-name", "ctf实战高手-v%s.zip" % ver,
                            "--node-id", NODE], capture_output=True, text=True, timeout=180)
        out = (p.stdout or "") + (p.stderr or "")
        if "KS_DRIVE_UPLOAD_OK" in out:
            print("PACK ok v%s -> 资料库（同 node 覆盖）" % ver)
        else:
            print("PACK fail %s" % out.strip().splitlines()[-1][:140] if out.strip() else "no output")
    except Exception as e:
        print("PACK skip %s" % str(e)[:120])
    return 0


def main():
    a = sys.argv[1:]
    if not a:
        print("next|read|start|submit|done|stat|clock|sync|wrap|pack"); return 1
    s = load(); c = a[0]; r = a[1:]
    try:
        if c == "next": return cmd_next(s)
        if c == "read": return cmd_read(s, r)
        if c == "start": return cmd_start(s, r)
        if c == "submit": return cmd_submit(s, r)
        if c == "done": return cmd_done(s, r)
        if c == "clock": return cmd_clock(s)
        if c == "stat": return cmd_stat(s)
        if c == "sync": return cmd_sync(s)
        if c == "wrap": return cmd_wrap(s)
        if c == "pack": return cmd_pack(s)
    finally:
        save(s)
    print("unknown:", c); return 1


if __name__ == "__main__":
    sys.exit(main())
