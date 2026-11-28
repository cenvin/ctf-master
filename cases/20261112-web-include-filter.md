# [ACTF2020 新生赛] Include · php://filter 读不 echo 的源码

- 日期：2026-11-12（Agent 自动刷第 3 题）
- 方向：Web / 文件包含读源码（BUUCTF 练习场）
- 靶机：`http://9bd664545a0e4dc1f2c0ea9c.http-ctf2.dasctf.com:80`
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{8dbdadf2-5728-406a-b39e-e6517a17bdb2}`

## 信号

1. 首页 55B，只有 `<a href="?file=flag.php">tips</a>`，PHP 7.3.13。`file` 参数 = 包含点。
2. `?file=flag.php` → `Can you find out the flag?`（48B），**无明文 flag**。
3. 不存在的文件 `nope_zzz.php` → 22B 空回显；说明确实走了 include，但被包含文件「只 echo 提示、不 echo flag」。

## 假设与排序

- **H1（先验最高）**：flag 在 `flag.php` 源码的变量/注释里，只是不输出 → 需要**读源码**而非看执行结果。理由：题名 Include + `?file=` 直指包含，而输出只有一句提示。
- H2：flag 在别的文件、需目录穿越 —— H1 成本更低，先验低。
- H3：命令执行 —— 无命令参数，读信号排除。

## 最小验证

`php://filter/read=convert.base64-encode/resource=flag.php` 一次命中，响应是 base64 串，解码得：

```php
<?php
echo "Can you find out the flag?";
//CTF2{8dbdadf2-5728-406a-b39e-e6517a17bdb2}
```

flag 就在**源码注释**里。

## 突破口

关键判断是「**被执行 ≠ 被看见**」：include 会执行 PHP，代码里的 `echo` 才是输出，注释/变量不会显示。所以不是找更多路径，而是换一条**让 PHP 把文件当文本输出**的通道——`php://filter` 的 `convert.base64-encode` 在 include 之前先把源码编码，执行阶段就只剩一串无害文本，base64 解回来即源码。

## 弯路 / 陷阱

- 别在「直接访问 flag.php / 猜其它文件名」上耗——输出形态（只有提示、无 flag）已经指明要读源码。
- base64 提取要用正则抓长串再解，别对整页 HTML 解。

## 沉淀

- 新工具：`scripts/web_classic_inject.py`（`--mode filter`），playbook「执行≠可见 · php://filter 读源码」，与第 1 题 LFI（穿越读文件）区分：那是读**别的文件**，这是读**当前文件源码**。
