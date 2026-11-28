# [NewStarCTF 2023] ErrorFlask · 调试页即源码

- 日期：2026-11-12（连刷 20 题 · 第 10 题）
- 方向：Web / 调试信息泄露（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`flag{Y0u_@re_3enset1ve_4bout_deb8g}`

## 信号

首页只有一句 `give me number1 and number2,i will help you to add`。`?number1=1&number2=2` 返回 `not ssti,flag in source code~3`。`?number1=a` → 500，带完整 Werkzeug Debugger 页（`CONSOLE_MODE`、`EVALEX`、`SECRET`）。

## 假设与排序

- **H1**：traceback 会打印每一帧的**源码行**，包括出题人的 `app.py` → 直接读代码，比算 PIN 便宜。
- H2：算 Werkzeug console PIN → 需要机器码/网卡 MAC，成本高，且不一定能拿到。
- H3：SSTI → 题面明说"not ssti"，且走的是 `int()` 转换，排除。

## 验证

```
?number1=a&number2=1
-> ValueError: invalid literal for int() ...
   File "/app/app.py", line 11, in hello
     flag = "flag{Y0u_@re_3enset1ve_4bout_deb8g}"
```

## 突破口

调试页把**出题人自己的源码**当作证据展示出来了。题面说 "flag in source code"，那就不是在暗示"去读文件"，而是字面意思。

## 陷阱

- 会本能地去算 console PIN（`SECRET` 都露出来了，看起来像要利用它），但源码就在同一个页面里。
- 只 grep `CTF2{` 会漏，因为这是老题保留了 `flag{...}` 原格式——**多前缀正则**是必需的。
