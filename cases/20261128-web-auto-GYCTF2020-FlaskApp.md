# 20261128 WEB · [GYCTF2020]FlaskApp

## 题目

- 来源：PCHAL-2026-2928（Easy）
- 题型：WEB

## 信号

base64 解密结果进入 Jinja2 模板；{{config}} 可回显，双引号/部分关键字被拦

## 突破口

用 \xNN 转义属性名经 attr() 拿到 config.__init__.__globals__['__builtins__']['open']，读 os.listdir('/') 发现的 /this_is_the_flag.txt

## 弯路 / 陷阱

FLAG 环境变量是 not_flag 诱饵；popen 被 WAF 拦时改走 builtins.open

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

后端把 base64 解码结果放进模板，{{config}} 回显确认 SSTI。WAF 拦双引号和常见关键字，但 Jinja 会把单引号字符串里的 \xNN 解码成真实字符，所以所有属性名逐字符转义后黑名单失效。FLAG 环境变量是 not_flag 诱饵，于是列根目录找到 /this_is_the_flag.txt；popen 被拦就改走 __builtins__.open。
