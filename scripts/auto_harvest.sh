#!/usr/bin/env bash
# auto_harvest.sh —— 定时任务收尾用：把做题记录自动灌进技能库并自检
#
# 为什么需要它：定时任务做完题就结束了，技能库一行没变 ——「刷题」和「变强」断开。
# 本脚本是那条回路的开关：任务侧只负责写 JSONL，这里负责导入 + 校验 + 汇报。
#
# 用法：
#   bash scripts/auto_harvest.sh                  # 扫 ../_harvest/*.jsonl
#   bash scripts/auto_harvest.sh <目录或文件>      # 指定输入
#   bash scripts/auto_harvest.sh --check          # 只自检，不导入
#
# 输入 JSONL 每行一题：
#   {"fid":"PCHAL-2026-5285","cat":"WEB","diff":"Easy","name":"BUU SQL COURSE 1",
#    "signal":"id 参数回显变化","key":"id=0 union select 1,load_file('/flag')","trap":"先爆库白跑"}
#
# 退出码：0 = 有导入或无新数据；1 = 导入失败（已回滚）；2 = 自检不通过
set -u
SKILL="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CASES="$SKILL/cases"
PLAYBOOK="$SKILL/references/playbook.md"
SKILLMD="$SKILL/SKILL.md"
DATE="$(date +%Y%m%d)"

log(){ printf '%s\n' "$*"; }

selfcheck(){
  local v cases entries bad=0
  v=$(grep -m1 '^version:' "$SKILLMD" | awk '{print $2}')
  cases=$(ls "$CASES"/*.md 2>/dev/null | wc -l | tr -d ' ')
  entries=$(grep -a '^### ' "$PLAYBOOK" 2>/dev/null | grep -avc '<模式名>' || echo 0)
  [ -f "$SKILLMD" ] || { log "FAIL 缺 SKILL.md"; bad=1; }
  [ -d "$CASES" ]   || { log "FAIL 缺 cases/"; bad=1; }
  [ -f "$PLAYBOOK" ]|| { log "FAIL 缺 playbook.md"; bad=1; }
  [ "$cases" -ge 59 ] || { log "FAIL cases 反而变少：$cases < 59"; bad=1; }
  [ "$entries" -ge 64 ] || { log "FAIL playbook 条目反而变少：$entries < 64"; bad=1; }
  grep -q "playbook 已有 $entries 条" "$SKILLMD" || {
    log "WARN SKILL.md 计数与实际不一致（实际 $entries 条），已就地修正"
    sed -i "s/playbook 已有 [0-9]\+ 条/playbook 已有 $entries 条/" "$SKILLMD"
  }
  log "check version=$v cases=$cases playbook=$entries"
  return $bad
}

[ "${1:-}" = "--check" ] && { selfcheck; exit $?; }

INBOX="${1:-$(dirname "$SKILL")/_harvest}"
[ -e "$INBOX" ] || { log "no-inbox  $INBOX 不存在，今天没有可导入的记录"; exit 0; }

# 收集待导入文件
if [ -d "$INBOX" ]; then
  mapfile -t FILES < <(ls -1 "$INBOX"/*.jsonl 2>/dev/null)
else
  FILES=("$INBOX")
fi
[ ${#FILES[@]} -eq 0 ] && { log "no-data   $INBOX 下没有 *.jsonl"; exit 0; }

# 合并 + 去空行，得到本次唯一输入
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
: > "$TMP/in.jsonl"
for f in "${FILES[@]}"; do
  grep -v '^\s*$' "$f" 2>/dev/null >> "$TMP/in.jsonl"
done
LINES=$(wc -l < "$TMP/in.jsonl" | tr -d ' ')
[ "$LINES" -eq 0 ] && { log "no-data   合并后 0 行"; exit 0; }

# 导入前备份，失败可回滚
cp "$PLAYBOOK" "$TMP/playbook.bak"; cp "$SKILLMD" "$TMP/skillmd.bak"
BEFORE_CASES=$(ls "$CASES"/*.md | wc -l | tr -d ' ')

log "harvest   $LINES 行 ← $(basename "$INBOX")"
OUT=$(cd "$SKILL/scripts" && python3 harvest.py --from "$TMP/in.jsonl" --date "$DATE" 2>&1)
RC=$?
log "$OUT"
if [ $RC -ne 0 ]; then
  cp "$TMP/playbook.bak" "$PLAYBOOK"; cp "$TMP/skillmd.bak" "$SKILLMD"
  # 回滚本批新写的 case（只删 auto 命名且本次新增的）
  find "$CASES" -name "$DATE-*-auto-*.md" -newer "$TMP/playbook.bak" -delete 2>/dev/null
  log "FAIL harvest rc=$RC，已回滚 playbook/SKILL.md"
  exit 1
fi

AFTER_CASES=$(ls "$CASES"/*.md | wc -l | tr -d ' ')
ADDED=$((AFTER_CASES - BEFORE_CASES))
if [ "$ADDED" -gt 0 ]; then
  # 处理完的输入归档，避免下次重复扫（harvest 本身也按 fid 去重，这是双保险）
  mkdir -p "$INBOX/.done"
  for f in "${FILES[@]}"; do [ -f "$f" ] && mv "$f" "$INBOX/.done/$(basename "$f").$(date +%H%M%S)"; done
  log "archived  ${#FILES[@]} 个 jsonl → $INBOX/.done/"
else
  log "noop      没有新题（全部命中 .harvest_index.json）"
fi

selfcheck || exit 2
log "OK 新增 $ADDED 篇 case，版本 $(grep -m1 '^version:' "$SKILLMD" | awk '{print $2}')"
log "NEXT 复核推理链：cases/$DATE-*-auto-*.md（自动条目只有信号/突破口/陷阱，为什么这样想仍需人工补）"
