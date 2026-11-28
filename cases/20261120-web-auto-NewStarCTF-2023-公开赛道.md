# 20261120 WEB · [NewStarCTF 2023 公开赛道]ez_sql

## 题目

- 来源：PCHAL-2026-2929（Easy）
- 题型：WEB

## 信号

字符型SQL注入,关键字大小写绕过,WEB

## 突破口

库无解法(WebSearch得WP:5列,ctf库,here_is_flag表)

## 弯路 / 陷阱

union Select爆flag,--+闭合失败改用#闭合成功

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
