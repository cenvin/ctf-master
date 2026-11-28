# 2026-11-12 WEB · 四位口令爆破 与 LFI 直读

## 题目

- 来源 / 题型 / 难度：BUUCTF · BUU BRUTE 1 / BUU LFI COURSE 1 / Easy

## 信号清单

1. `BRUTE 1`：登录页 + 提示「密码是 4 位数字」→ 10⁴ 次请求，本地实测 1.2 秒。
2. `LFI COURSE 1`：`?file=` 参数直接回显文件内容 → 连伪协议都不用，`?file=/flag`。

## 验证过程

| 题目 | 关键 |
|---|---|
| BRUTE 1 | GET 表单 `?username=admin&password=NNNN`；成功页与错误页**长度不同**，用它做判据 |
| LFI COURSE 1 | `?file=/flag` 直接读；若被拦，退化到 `php://filter/convert.base64-encode/resource=index.php` 看源码找真路径 |

## 弯路

- BRUTE 1 手写 `for` 循环 + `curl`，4000 次花了 3 分钟（每次 fork 一个进程）；改用 requests 长连接后 1.2 秒 —— **爆破的瓶颈永远是进程启动，不是网络**。
- LFI 一开始就上伪协议，其实 `?file=/flag` 一次就中；**先最简单，再上技巧**。

## 沉淀

> 爆破三要素：① 参数名与编码 ② 成功判据（长度差 / 关键字 / 状态码）③ 长连接复用。
> LFI 顺序：绝对路径直读 → 相对路径穿越 → `php://filter` 看源码 → 日志/包含链。
> 工具：`scripts/web_login_brute.py`（自动判命中 + 长度分布兜底）、`scripts/web_lfi_whitelist.py`。
