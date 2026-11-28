# [护网杯 2018] easy_tornado · SSTI 拿 cookie_secret，再算 filehash

- 日期：2026-11-12（连刷 11 题 · 第 10 题）
- 方向：Web / Tornado SSTI（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{4ca00c94-68d4-4d0d-84ed-2abd80ebf2f6}`

## 信号

1. 首页三个链接都带 `filehash`：`/file?filename=/flag.txt&filehash=3ca2...`
2. `/flag.txt` → `flag in /fllllllllllllag`
3. `/welcome.txt` → `render`（Tornado 模板渲染提示）
4. `/hints.txt` → `md5(cookie_secret+md5(filename))`

## 假设与排序

- **H1**：Tornado 的 `/error?msg=` 会把 msg 丢进模板渲染 → SSTI 泄露 `handler.settings`（含 `cookie_secret`）。
- H2：直接爆破 filehash → 不可能（md5）。
- H3：读 `/fllllllllllllag` 不需要 hash → 试过，403/404，必须带正确 hash。

## 验证

1. `/error?msg={{handler.settings}}` → `{'cookie_secret': 'df9bc5b2-...'}`。
2. `filehash = md5(cookie_secret + md5("/fllllllllllllag"))` 本地计算。
3. `/file?filename=/fllllllllllllag&filehash=<算出的>` → flag。

## 突破口

`hints.txt` 把**算法**给了，缺的只是 `cookie_secret`；而 `welcome.txt` 的 `render` 是"这个站会渲染模板"的提示。三步串起来：渲染 → 读 settings → 算 hash。缺任何一步都走不通，所以要按提示链**逐环补齐**，而不是单点爆破。

## 陷阱

- `md5(filename)` 是 **hex 字符串**（32 字符）参与第二次拼接，不是原始字节。
- `handler.settings` 在 Tornado 里是应用设置，`self.application.settings` 等价；本题前者即可。
- `/flag.txt` 的内容只是"flag in /fllllllllllllag"，不是 flag 本身。

## 沉淀

- playbook「提示链：算法 + 缺失密钥 + 渲染入口」；SSTI 分支从 Jinja2 扩到 Tornado。
