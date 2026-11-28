# [极客大挑战 2019] LoveSQL · 从登录绕过到 union 数据通道

- 日期：2026-11-12（Agent 连做第 2 题）
- 方向：Web / SQLi（BUUCTF 练习场）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{8b852447-557d-4a41-9a77-a0e98a8a1383}`

## 信号

1. 登录页 `GET check.php?username=&password=`，页面写「用 sqlmap 是没有灵魂的」，并暗示「我把它们放在了那个地方」。
2. `username=admin'` → MariaDB 明文 `You have an error in your SQL syntax`；`' or 1=1#` 等万能密码全部回显 `ur password is 'd227546e61efead5630d924645a30dbb'`（一个 md5，不是 flag）。
3. 万能密码只让 WHERE 恒真 → 回显的是**结果集第一行**，说明 flag 不在第一行。

## 假设与排序

- **H1**：字符型注入，`#` 可注释尾部 → 已由报错与万能密码确认。
- **H2（关键修正）**：flag 在别的库/表/行，需要一条「把任意查询结果送进回显位」的通道，即 union select。
- H3：flag 就是那条 md5 的明文 → 题面提示「放在那个地方」且格式不符，先验低。

## 最小验证

按固定顺序推进，每步只改一个变量：

| 实验 | 结果 | 排除/确认 |
|---|---|---|
| `union select 1..N#` 定列数 | N=3 不报错，回显 `Hello 2！ Your password is '3'` | 3 列，2/3 位可见 |
| 裸 `CTFMARK77` 放各列找回显位 | 报「回显位=1」，但换表达式后全输出 0 | **误判**：裸标记被当列名，`Unknown column 'CTFMARK77'` 报错信息回显了标记串 |
| 改 hex 字面量 `0x4354464d41524b3737` + 要求响应无 SQL 报错 | 回显位=2 | 确认，探针污染被排除 |
| `database()` / `information_schema.tables` / `columns` | 库 `geek`，表 `geekuser,l0ve1ysq1`，列 `id,username,password` | 定位到目标表 |
| dump `l0ve1ysq1` | 末行 `16|flag|CTF2{...}` | 命中 |

## 突破口

区分两种通道：**登录绕过**（改变 WHERE，只能拿第一行）与 **union 数据通道**（追加一条完整查询，可把任意子查询放进回显位）。题面「放在那个地方」正是提示要换通道，而不是继续撞万能密码。

## 弯路 / 陷阱

- **探针污染**：验证「哪列会回显」时，标记必须是**合法字面量**（hex / 带引号字符串），且判据要同时排除报错响应；否则错误信息里的标记串会造成全量误报。这是「探针无区分度」的 SQL 变体。
- `group_concat(table_name)` 不带 `from` 会报 `Unknown column`；要显式查 `information_schema`。
- 别凭题名套 BUUCTF 标准答案表名，先 `information_schema` 实测。

## 沉淀

- 新增 playbook「union 数据通道 · 回显位判定陷阱」，`reasoning.md` 认知陷阱加「探针污染」。
- 新工具 `scripts/web_sqli_union.py`（hex 标记定回显位、自动爆库表列、逐表 dump）。
