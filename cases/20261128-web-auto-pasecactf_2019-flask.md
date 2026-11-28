# 20261128 WEB · [pasecactf_2019]flask_ssti

## 题目

- 来源：PCHAL-2026-2147（Easy）
- 题型：WEB

## 信号

nickname 回显进 Jinja2 模板；{{7*7}}=49；过滤 . _ 单引号

## 突破口

用 \x5f 转义经 attr() 构造 __globals__ 拿到 os；读 /app/app?py 得到 XOR 编码逻辑，本地还原 config[flag]

## 弯路 / 陷阱

decode 函数是 x ^ line[x] ^ key[::-1][x] ^ key2[x]，漏掉索引 x 会得到近似但错误的 flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

SSTI 里过滤 . _ 单引号，先用 \x5f 转义构造属性名验证可行性。RCE 拿到后出现 FLAG=not_flag，于是转向源码审计：flag 文件已被删除，只剩 config 中的异或串；decode 函数里的索引 x 是最容易漏掉的一项。
