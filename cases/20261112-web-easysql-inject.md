# [极客大挑战 2019] EasySQL · 字符型 SQL 注入万能密码

- 日期：2026-11-12（Agent 自动刷第 2 题）
- 方向：Web / SQLi（BUUCTF 练习场）
- 靶机：`http://60c2861e559b75eb1f767ad0.http-ctf2.dasctf.com:80`
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{a669019a-9c14-42b5-8975-c0f7d93b1c1b}`

## 信号

1. 登录页 `GET check.php`，参数 `username` / `password`，PHP 7.3.11，零过滤提示。
2. 正常值 → `NO,Wrong username password！！！`（550B）。
3. `username=admin'` → 回显 `You have an error in your SQL syntax ... near 'admin''`（678B，MariaDB）。`password=admin'` → `near ''admin'''`。
4. 报错把拼接边界直接画出来了：`username` 处是 `'<值>'`，`password` 处多一层引号——典型字符型拼接。

## 假设与排序

- **H1（先验最高）**：字符型 SQL 注入，闭合单引号 + 恒真 + 注释尾部即可绕过登录。理由：有报错回显、零过滤、题名 EasySQL。
- H2：需联合查询拖库拿 flag —— H1 成立时通常登录即给 flag，先验低，H1 失败再考虑。
- H3：弱口令 —— 报错已经证明是注入面，读信号阶段排除。

## 最小验证

先基线对比（正常值 vs 单引号）确认注入面，再**只改一个变量**：单引号闭合 + `or 1=1` + `#` 注释。`username=' or 1=1#` 第一发即回 flag，未继续撞其它形态。

## 突破口

不是「记住万能密码字符串」，而是从报错 `near 'admin''` 反推出 SQL 语句形状 `WHERE username='<V>' AND password='<V>'`，于是知道 `#` 能注释掉后面的 `AND`，`or 1=1` 让 WHERE 恒真。**报错回显是免费的语句形状图**。

## 弯路 / 陷阱

- GET 传 `#` 必须 URL 编码（用 `requests` 的 params 自动处理），直接拼 URL 会被当锚点截断。
- 别一上来跑 sqlmap；有明文报错时，一次手工探针比工具更快也更可解释。

## 沉淀

- 新工具：`scripts/web_classic_inject.py`（`--mode sqli`），playbook「字符型注入 · 报错即语句图」，`reasoning.md` 解释器拼接归约。
