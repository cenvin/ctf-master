# [极客大挑战 2019] BabySQL · 替换式过滤的双写与三个隐藏坑

- 日期：2026-11-12（连刷 11 题 · 第 4 题）
- 方向：Web / SQLi（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{7303cc87-39b4-4473-af02-34ed3fd51230}`

## 信号

1. `admin'` → MariaDB 报错；`admin' or 1=1#` → 报错（`or` 消失）
2. `admin' oorr 1=1#` → **登录成功**；`admin' ununionion seselectlect 1,2,3#` → 成功
3. 结论：过滤不是"拦下请求"，而是**把关键词替换为空**（`str_replace`），所以双写能还原

## 假设与排序

- **H1**：替换式黑名单，双写绕过。`oorr` 命中即确认。
- H2：大小写绕过 → `or` 不区分大小写也会被删，先验低。
- H3：注释符替代空格 → 空格未被过滤，不需要。

## 验证与三个坑

| 步骤 | 现象 | 结论 |
|---|---|---|
| `... frfromom information_schema.tables` | `Table 'infmation_schema.tables' doesn't exist` | **`or` 被删**（inf**or**mation → infmation），需 `infoorrmation_schema` |
| `... from flag` | `Unknown column 'flag'` | **`from` 也被删**，`select * flag` 才报列不存在 |
| `... table_name=0x666c6167` 查列 | 空 | 表名是 **`Flag`**（大写），Linux 下表名大小写敏感 |
| `ctf.Flag` | 出 flag | flag 在 **`ctf` 库**，不在当前 `geek` 库 |

## 突破口

先把"报错里的残留语句"当成过滤器的**输出**来读：`infmation_schema` 说明删的是 `or`，`Unknown column 'flag'` 说明删的是 `from`。看清每个词被删成什么，才知道该双写谁。**双写必须对每一个被删的词分别做**，不能只双写 `select/union`。

## 陷阱

- 只双写 `select/union` 会在 `from`、`or` 上翻车（本题两层）。
- 表名大小写与跨库是最容易被"印象套题"带偏的两点：同系列 LoveSQL 在 `geek` 库，本题 flag 在 `ctf` 库的 `Flag` 表。

## 沉淀

- playbook「替换式过滤 = 每个被删词都要双写」；reasoning 补「从报错残留反推过滤词」与「表名大小写/跨库」。
