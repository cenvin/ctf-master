# 20261128 WEB · [NewStarCTF 2023 公开赛道]medium_sql

## 题目

- 来源：PCHAL-2026-2937（Easy）
- 题型：WEB

## 信号

id 参数可注入；用不存在的 id 加 || (条件) 得到布尔通道：真回显 TMP0919 行，假回显 id not exists

## 突破口

WAF 大小写敏感：SeLeCt/FrOm 可过，union/ord/substr/ascii 被拦；用 hex(mid(...))>'XX' 二分读出 ctf.here_is_flag.flag

## 弯路 / 陷阱

先画过滤边界再选函数；ascii/ord 被拦不代表盲注不可行，hex+字符串比较是等价通道

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

布尔通道用不存在 id 构造，真回显第一行、假回显 not exists。select/from 是大小写敏感的黑名单，所以先改大小写；ord/substr/ascii 被拦后改用 hex(mid()) 的字符串比较做二分——过滤词表只拦字符形状，不拦等价读取能力。
