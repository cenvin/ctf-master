# [极客大挑战 2019] Secret File · 黑名单恰好给 filter 让路

- 日期：2026-11-12（连刷 11 题 · 第 2 题）
- 方向：Web / 文件包含（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{c11cd7cd-e870-4c1b-9263-ba6c5e9da70f}`

## 信号

1. 首页隐藏链接 `Archive_room.php` → 再链 `action.php` → 落到 `end.php`（"没看清么？回去再看看"）。
2. `secr3t.php` 直接 `highlight_file` 给源码：
   `if(strstr($file,"../")||stristr($file,"tp")||stristr($file,"input")||stristr($file,"data")){ exit("Oh no!"); } include($file);`
   并注释「flag 放在 flag.php 里」。

## 假设与排序

- **H1**：`flag.php` 直接访问只显示"你看不到我"，flag 在执行时 `echo` 不出来（在源码/注释里）→ 需要**读源码**，走 `php://filter`。
- H2：`data://` / `php://input` → 分别被 `data`、`input` 黑名单挡住，排除。
- H3：远程包含 `http://` → 含 `tp`（`http`），排除。

## 验证

逐条对照黑名单：
- `../` ✔ 不含
- `tp` ✔ `php://filter` 里没有连续 `tp`
- `input` ✔ 不含
- `data` ✔ 不含

`?file=php://filter/read=convert.base64-encode/resource=flag.php` → base64 解回源码，命中 flag。

## 突破口

黑名单**看起来**封死了三条包含通道（`../`、远程、input/data），但它没封 `php://filter`——因为 `filter` 里没有它列举的任何一个子串。出题人列的是"常见攻击串"，不是"所有协议"。判断标准应是"还有哪些协议没被覆盖"，而不是"还能怎么变形被拦的词"。

## 陷阱

- `end.php` 说"回去再仔细看看"，是在提示用抓包/源码视角看**中间跳转**，不是让你在 end.php 上继续找。
- `secr3t.php` 的 `tp` 过滤会顺带封掉 `http`，所以别先试远程包含浪费请求。

## 沉淀

- playbook「黑名单枚举的是攻击串、不是协议集合」；复用 `web_classic_inject.py --mode filter`。
