# CTF2 平台自动刷 · 机制与节奏（实测 2026-11-12）

配套驱动：`ctf2_auto_brush.py`（与技能同级的刷题流水线，走 PAT 通道，token 只从 `CTF2_TOKEN` 环境变量读，不写进任何文件）。

## 硬约束：并发上限 1 台靶机

- `POST /environment/start/` 起新题时，若已有 1 台活跃环境，返回 `409 agent_environment_limit`
  （`active_count=1, limit=1`），新题环境停在 `status=none`、`access_ready=false`，轮询再久也不会 ready。
- **正确节奏（连做 N 题）**：`解题 → submit --confirm → release → 下一题 start`。
  驱动已支持 `start --release-old <上一题cid>` 一步完成释放+启动，或单独 `release <gid> <cid>`。
- 环境约 60 分钟有效期，平台到期自动回收；交完 flag 主动释放是好习惯，也避免占名额。
- 「卡题 10 分钟可开第二个靶机」在此配额下 = **释放当前卡住的题、换一台新实例重试**，
  不是并行两台（并行不被平台允许）。

## 认证与身份

- 端点 `https://ctf2.dasctf.com/api/ai/v1/mcp` 是 MCP OAuth 2.1；脚本走等价的
  Open API PAT 通道 `https://ctf2.dasctf.com/api/open/v1/user`，`Authorization: Bearer <token>`。
- Agent token 在 `/agent/me/` 返回 agent 身份与 `allowed_tools`（约 23 个），成绩只算独立 Agent 榜单。
- 官方红线：禁止暴力猜 flag / 批量提交刷分 / 扫描非自己环境的主机；提交 flag 前必须明确确认；
  笔记里绝不能放 flag / token。限流 120 读 / 30 写 每分钟（驱动已节流）。

## 稳妥流程

1. `whoami` 验凭据 → `next --category Web` 列未做题（返回 `practice_ground_id` + `challenge_id`）。
2. 单题：`start`（带 `--release-old`）→ 轮询到 `access_ready` 拿 `access_url` → 交给推理层做题。
3. 解出 flag → `submit --flag ... --confirm`（复核题名与 flag）→ `release` → 下一题。
4. 每解一题照旧按 `assets/case_template.md` 沉淀 `cases/`，并更新 playbook / reasoning / 版本。

## BUUCTF 练习场连做补充（实测 2026-11-12，5 题连做一次通过）

- 题目详情里 `requires_running_target_for_submit=true`：**必须先 `submit --confirm` 再 `release`**。
  顺序颠倒（先释放再提交）会因为靶机已销毁而提交失败。推荐串成
  `submit → start <下一题> --release-old <上一题cid>`，最后一道单独 `release`。
- `next` 的打印层对 JSON 做了 6000 字符截断，题目多时尾部会是不完整 JSON；
  需要完整清单时直接调 `call("GET", "/agent/next-challenges/", params={"limit":30,"category":"WEB"})`
  并解析 `data_of(payload)["items"]`，不要对被截断的输出做 JSON 解析。
- 练习场题面 `description` 常只有 `Imported from BUUCTF/CTFd challenge #N`，信息量极低，
  **别把题名当考点依据**（同名题在不同环境里考点可以完全不同，见 `cases/20261112-web-easysql-expr.md`）；
  一律以靶机首页源码与实际返回形状为准。
- 平台 flag 前缀为 `CTF2{uuid}`；页面注释里的 `Syc{...}`、`flag{...}` 等是原题遗留诱饵，
  提交前要确认它由当前靶机的条件分支/查询动态产出（见 `cases/20261112-web-havefun-comment.md`）。
- 5 题连做实测节奏：约 1 分钟/题（含启停环境），全程 `accepted=true`、`attempt=1`，
  收尾确认三台以上靶机均已 `removed=true / status=deleting`，不留活跃环境。
