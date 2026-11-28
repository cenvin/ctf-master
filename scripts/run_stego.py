#!/usr/bin/env python3
# run_stego.py - CTF 隐写一键 sweep: 自动识别类型并跑对应检查
# 设计要点 (2026-09-24 修复):
#   - 优先用同目录 .venv 的 python 跑子进程, 避免"启动脚本的 python 没装 Pillow"导致静默失败
#   - 子进程输出先捕获再打印, 保证显示顺序在对应分隔符之下
#   - 任意组件发现**确信 flag** 后立即停止后续扫描(省时), SUMMARY 直接给出 flag
#   - 导出文件写到脚本目录, 不污染源文件所在目录(如 Desktop)
import argparse
import os
import re
import subprocess
import sys

import stego_core as sc

IMG_EXT = {".png", ".bmp", ".gif", ".jpg", ".jpeg", ".tiff", ".webp"}

# 工具回显里的磁盘路径要先剔除再找 flag。
# 否则目录名会被 FLAG_RE 的 "kw[-:]=token" 分支误吃:
#   D:\tools\ctf-toolbox\...  ->  "ctf" + "-" + "toolbox" 被当成 flag 上报。
# (2026-10-28 修复: 工具箱挪到 ctf-toolbox 目录后暴露)
_DISK_PATH = re.compile(r"(?:[A-Za-z]:[\\/]|(?:^|[\s\"'(=])/(?:[\w.-]+/)+)[^\s\"')]*")

# 强信号(出现即视为已确认 flag, 可提前结束)
STRONG_KEYS = ("[HIT]", "内含 flag", "<== FLAG", "解包成功")


def pick_python(here):
    for rel in (os.path.join("Scripts", "python.exe"),
                os.path.join("bin", "python")):
        cand = os.path.join(here, ".venv", rel)
        if os.path.exists(cand):
            return cand
    # 没有自带 venv 时用当前解释器, 但必须先确认它有 Pillow。
    # 否则 LSB 层会「静默失败」—— 输出正常、就是不出 flag, 比直接报错坑得多。
    try:
        subprocess.run([sys.executable, "-c", "import PIL"], check=True,
                       capture_output=True, timeout=60)
    except Exception:
        print("[!] 当前 Python 缺少 Pillow, 图片/音频隐写层无法运行。", file=sys.stderr)
        print("    安装: %s -m pip install pillow numpy" % sys.executable, file=sys.stderr)
        print("    或用带 Pillow 的 venv 解释器启动本脚本。", file=sys.stderr)
        sys.exit(3)
    return sys.executable


def run(py, script, *args, timeout=600):
    try:
        r = subprocess.run([py, script, *args], capture_output=True, text=True,
                           timeout=timeout)
    except FileNotFoundError:
        return f"[!] 找不到解释器: {py}"
    out = r.stdout or ""
    if r.returncode != 0 and r.stderr.strip():
        tail = "\n".join(r.stderr.strip().splitlines()[-3:])
        out += f"\n[子进程非零退出 rc={r.returncode}]\n{tail}\n"
    return out


def harvest(block, found):
    """从组件输出里抽取 flag 候选; 返回是否有强信号命中(可提前结束)。

    关键: **不预过滤行** —— forensic 的 "flag/key 相关字符串"、[ascii] 等行
    不带任何 HIT 标记, 若只扫 HIT 行会导致"flag 明明打印了但 SUMMARY 说没有"。
    (2026-09-24 修复)
    """
    strong = False
    for line in block.splitlines():
        # 先抹掉磁盘路径, 避免 "ctf-toolbox" 这类目录名被当成 flag
        scan_line = _DISK_PATH.sub(" <path> ", line)
        m = sc.FLAG_RE.search(scan_line.encode("latin1", "replace"))
        if not m:
            continue
        t = m.group(0).decode("latin1", "replace")
        if t not in found:
            found.append(t)
        if any(s in line for s in STRONG_KEYS):
            strong = True
    return strong


def main():
    ap = argparse.ArgumentParser(description="CTF 隐写一键扫描")
    ap.add_argument("file")
    ap.add_argument("--minlen", type=int, default=6)
    ap.add_argument("--zip-timeout", type=int, default=600,
                   help="ZIP 真加密明文攻击(bkcrack)子进程超时秒数; "
                        "大压缩包可能要 5-10 分钟, 不够就调大")
    ap.add_argument("--deep", action="store_true",
                    help="LSB 深度扫描 (bit0-7 + 抽样 step/列优先), 慢很多但覆盖更广;"
                         "快速档没出结果时用")
    args = ap.parse_args()
    f = args.file
    ext = os.path.splitext(f)[1].lower()
    here = os.path.dirname(os.path.abspath(__file__))
    py = pick_python(here)
    found = []

    print("=" * 60)
    print(f"STEGO SWEEP: {f}")
    print(f"[*] 使用解释器: {py}")
    print("=" * 60)

    # 1) forensic (快速, 常命中文件层)
    print("\n--- forensic_scan ---")
    o = run(py, os.path.join(here, "forensic_scan.py"), f, "-m", str(args.minlen))
    print(o)
    stop = harvest(o, found)

    # 1.5) ZIP 真加密明文攻击(bkcrack) —— 仅当输入是 .zip 且 forensic 还没定位时
    #      真加密压缩包对 forensic/LSB 都无响应, 必须先用已知明文拿到内部密钥再解密
    if not stop and ext == ".zip":
        print("\n--- zip_real_crack (ZIP 真加密明文攻击) ---")
        o = run(py, os.path.join(here, "zip_real_crack.py"), f,
               "--timeout", str(args.zip_timeout),
               timeout=args.zip_timeout + 30)
        print(o)
        stop = harvest(o, found)

    # 2) 图像 / 音频 (仅当尚未确认 flag 时继续)
    if not stop:
        if ext in IMG_EXT:
            tag = "深度" if args.deep else "综合"
            print(f"\n--- lsb_deep ({tag} LSB 扫描) ---")
            out = os.path.join(here, os.path.basename(f) + ".lsb_all.bin")
            lsb_args = [f, "--out", out]
            if args.deep:
                lsb_args.append("--deep")
            o = run(py, os.path.join(here, "lsb_deep.py"), *lsb_args)
            print(o)
            stop = harvest(o, found)
            if os.path.exists(out):
                print(f"[+] 原始 LSB 字节流已导出 -> {out}")
        elif ext == ".wav":
            print("\n--- lsb_audio (LSB 提取 + 频谱图) ---")
            spec = os.path.join(here, os.path.basename(f) + ".spectrogram.png")
            o = run(py, os.path.join(here, "lsb_audio.py"), f, "--spectrogram", spec)
            print(o)
            stop = harvest(o, found)
        else:
            print(f"\n[!] 扩展名 {ext} 无对应隐写模块; 仅运行了 forensic_scan。")
    else:
        print("\n[*] 已在 forensic 层定位 flag, 跳过后续扫描。")

    # 3) misc 通用解法: 编码链 / 零宽 / PNG宽高铁暴 / GIF分帧 / ZIP伪加密
    #    放最后 => 不会抢占命中率最高的 LSB 层; 且它很快(~1s)
    if not stop:
        print("\n--- misc_auto (编码链/零宽/PNG宽高铁暴/GIF分帧/ZIP伪加密) ---")
        o = run(py, os.path.join(here, "misc_auto.py"), f)
        print(o)
        harvest(o, found)

    # 4) SUMMARY
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    if found:
        print(f"[✓] 已定位 {len(found)} 个 flag:")
        for fl in found:
            print(f"    >>> {fl}")
        return 0
    print("[x] 未在 forensic / LSB 层发现 flag。")
    print("    仍可能: steghide/outguess/stepic(需外部工具+口令)、盲水印/双图、")
    print("    视觉/OCR 层、MP3/PDF。")
    print("    可重试: python run_stego.py <file> --deep  (扫 bit0-7 + 抽样/列优先, 慢很多)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
