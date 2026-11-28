#!/usr/bin/env bash
# sandbox_bootstrap.sh - 新沙箱 60 秒补齐 CTF 常用工具（幂等，可重复跑）
#
# 为什么需要它：定时任务/新会话跑在**独立沙箱**里，默认只有 python3 + curl，
# 遇到 RAR / UPX / 7z / Rabbit / 中文电码就会「工具缺失 → 跳过」。
# 本脚本把这些缺口一次性补齐，跑完打印 READY 与能力清单。
#
# 用法：bash sandbox_bootstrap.sh [--full]
#   --full  额外装 angr / z3 等重依赖（约 3~5 分钟，PWN/RE 才需要）
set -u
export DEBIAN_FRONTEND=noninteractive
OK=""; FAIL=""

note() { printf '  %-28s %s\n' "$1" "$2"; }
have() { command -v "$1" >/dev/null 2>&1; }

# ---------- 1. apt 基础包（一次装完，失败不阻塞） ----------
if have apt-get; then
  ( apt-get update -qq && apt-get install -y -qq --no-install-recommends \
      unrar-free p7zip-full binwalk file xxd 2>/dev/null ) >/dev/null 2>&1
fi
for t in unrar-free 7z binwalk file xxd strings; do
  have "$t" && OK="$OK $t" || FAIL="$FAIL $t"
done

# ---------- 2. unrar 官方静态包（Debian 的 unrar-free 解不了 RAR5） ----------
if ! have unrar || ! unrar 2>&1 | grep -qi 'rarlab'; then
  if curl -sL --max-time 60 -o /tmp/rar.tgz https://www.rarlab.com/rar/rarlinux-x64-624.tar.gz \
     && tar xzf /tmp/rar.tgz -C /tmp 2>/dev/null; then
    cp -f /tmp/rar/rar /tmp/rar/unrar /usr/local/bin/ 2>/dev/null && OK="$OK rarlab-unrar"
  fi
fi

# ---------- 3. UPX（apt 的 upx-ucl 与官方 release 二选一） ----------
if ! have upx; then
  ( apt-get install -y -qq upx-ucl ) >/dev/null 2>&1
fi
have upx && OK="$OK upx" || FAIL="$FAIL upx"

# ---------- 4. Python 常用库 ----------
PYBIN=$(command -v python3 || command -v python)
if [ -n "${PYBIN:-}" ]; then
  "$PYBIN" -m pip install -q --break-system-packages \
    pycryptodome gmpy2 z3-solver requests pyzbar opencv-python-headless zxing-cpp \
    capstone scapy pillow 2>/dev/null \
  || "$PYBIN" -m pip install -q \
    pycryptodome gmpy2 z3-solver requests pyzbar opencv-python-headless zxing-cpp \
    capstone scapy pillow 2>/dev/null
  for m in Crypto gmpy2 z3 requests cv2 zxingcpp capstone scapy PIL; do
    "$PYBIN" -c "import $m" 2>/dev/null && OK="$OK py:$m" || FAIL="$FAIL py:$m"
  done
fi

# ---------- 5. Node + crypto-js（Rabbit / RC4 / 各种 crypto-js 变体唯一可靠解） ----------
if have node; then
  mkdir -p "$HOME/.ctf_node" && cd "$HOME/.ctf_node" 2>/dev/null
  [ -d node_modules/crypto-js ] || npm i crypto-js --silent --no-audit --no-fund >/dev/null 2>&1
  [ -d node_modules/crypto-js ] && OK="$OK node:crypto-js" || FAIL="$FAIL node:crypto-js"
  cd - >/dev/null 2>&1
fi

# ---------- 6. --full：逆向重武器 ----------
if [ "${1:-}" = "--full" ] && [ -n "${PYBIN:-}" ]; then
  "$PYBIN" -m pip install -q --break-system-packages angr pwntools 2>/dev/null \
    || "$PYBIN" -m pip install -q angr pwntools 2>/dev/null
  "$PYBIN" -c "import angr" 2>/dev/null && OK="$OK angr"
  "$PYBIN" -c "import pwn" 2>/dev/null && OK="$OK pwntools"
fi

echo "================================"
echo "OK   :$OK"
[ -n "$FAIL" ] && echo "MISS :$FAIL"
echo "未装上的项不影响主流程：遇到对应题型时改用纯 Python 兜底（见 references/usage.md）"
echo "READY"
