# 20261129 WEB · WEB4

## 题目

- 来源：PCHAL-2026-2296（Easy）
- 题型：WEB

## 信号

?ip= 参数 ping，| 可命令执行，空格/flag/*/? 被拦

## 突破口

echo galf|rev 造出 flag 字符串 + $IFS 代替空格，cat flag.php

## 弯路 / 陷阱

与 Ping Ping Ping 同型顺序正则，复用等价于字典的构造思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
