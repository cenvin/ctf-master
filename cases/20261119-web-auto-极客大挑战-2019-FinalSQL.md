# 20261119 WEB · [极客大挑战 2019]FinalSQL

## 题目

- 来源：PCHAL-2026-1314（Easy）
- 题型：WEB

## 信号

search.php?id SQL盲注,WAF拦and/or/substr,regexp返Error

## 突破口

库命中select(flag)from(flag)但表名问题

## 弯路 / 陷阱

盲注需大量请求超4分钟,缺绕过WAF思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
