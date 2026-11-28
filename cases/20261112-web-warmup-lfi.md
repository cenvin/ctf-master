# [HCTF 2018]WarmUp · 白名单文件包含（校验串≠包含串）

- 日期：2026-11-12
- 方向：Web / LFI（BUUCTF 练习场，Agent 自动刷第 1 题）
- 靶机：`http://56dd30bfa3ab0720d695d34e.http-ctf2.dasctf.com:80`
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{44071cfb-63e6-4d0e-86cb-f07a296b260b}`

## 信号（观察）

1. 首页 354 字节，仅一张图 + 注释 `<!--source.php-->`；响应头 `X-Powered-By: PHP/5.6.36`、`Server: openresty`。
2. `source.php` 直接 `highlight_file(__FILE__)` 给出**全部源码**：类 `emmm::checkFile(&$page)` + `include $_REQUEST['file']`。
3. 白名单只有 `source.php` / `hint.php`；`checkFile` 三重判定：① 原串 in_array ② `mb_substr($page,0,mb_strpos($page.'?','?'))` 取 `?` 前再比对 ③ **先 `urldecode($page)` 再取 `?` 前**比对。
4. 命中白名单后执行 `include $_REQUEST['file']` —— **参数是原始串，未被 ②③ 改写**。
5. `hint.php` 直出文字：`flag not here, and flag in ffffllllaaaagggg`（免费给出目标文件名）。

## 假设与排序

- **H1（先验最高）**：校验与包含用不同字符串 → 造 `?` 让 ① 不过、②/③ 截出白名单值通过，`?` 后的 `../` 仍留在 include 路径 → 任意文件读。理由：源码把「校验对象」和「包含对象」明确写成两个不同的量，这是出题人故意的不自然处。
- H2：`%253f` 二次编码走 phpmyadmin CVE 老路 —— 属 H1 的一个变体，不是独立假设。
- H3：SQL 注入 / 弱口令 —— 无任何数据库交互、无登录框，读源码阶段即排除。

## 最小验证（能证伪，先本地再联网）

关键动作：**先在本地用 Python 复刻 `checkFile` 三重判定**，把候选构造筛成「能过白名单」的少数几个，再只对这几个发靶机请求——不是拿一堆 payload 去撞。

本地复刻结果：

| 构造 | 判定 |
|---|---|
| `source.php` / `hint.php` | ① 原串通过 |
| `hint.php?/../../../../ffffllllaaaagggg` | ② 截断(?前)通过 |
| `hint.php%3f/../../../../...` | ③ urldecode 后截断通过 |
| `hint.php%253f/../../../../...` | **拒绝**（本地即证伪，省一次无效请求） |

靶机只发第一个能过校验的构造 `file=hint.php?/../../../../ffffllllaaaagggg` → 200，响应尾部（源码高亮 `?>` 之后）追加 `CTF2{...}`，**第一发即命中，未继续撞层数**。确认 flag 来自被 include 进来的目标文件，不是 hint 的固定文案。

## 突破口

**校验串 ≠ 包含串**：`checkFile` 用 `?` 截断（或解码后截断）的 `hint.php` 过白名单，而 `include` 拿到的是完整的 `hint.php?/../../../../ffffllllaaaagggg`。PHP 把 `hint.php?` 视为一个不存在的目录/`?` 被当作查询分隔，路径规范化后 `../` 逐级回到根，落到 `ffffllllaaaagggg`。突破口是「两个对象不一致」，不是「某个魔法 payload」。

## 弯路 / 陷阱

- 不要凭题名 WarmUp 直接套「标准答案是 `source.php?../`」——本题从源码推出 ②/③ 两条路都通，`hint.php` 前缀同样有效。印象会掩盖可迁移的原理。
- `%253f` 二次编码在本题**被本地复刻直接判拒绝**（urldecode 一次后是 `%3f` 不是 `?`，截不出白名单值），说明「phpmyadmin CVE 形态」不能无脑套到所有同源改写题。
- flag 不是分片、也不在注释里，而是**追加在源码高亮输出之后**的纯文本；只看「页面开头」会漏，要扫全文。
- 穿越层数先取 4，命中即停；不为「确认更多层数」继续发请求。

## 沉淀

- 新工具：`scripts/web_lfi_whitelist.py`（本地复刻判定 → 只发可过构造 → 命中即停）。
- 新思路：playbook「白名单校验/包含对象错位 · Web/LFI」。
- 方法论：`reasoning.md` 补「先复刻校验逻辑再联网」的降噪原则（可证伪实验放本地）。
- 信条 #1 再 +1 佐证（突破口在出题人留下的不自然处：校验与包含用两个量）。
