# 20261118 WEB · [极客大挑战 2019]FinalSQL

## 题目

- 来源：PCHAL-2026-1314（Easy）
- 题型：WEB

## 信号

极客大挑战FinalSQL,参数id在search.php,盲注通道:真=NO!Not this/假=ERROR！！！

## 突破口

库命中盲注套路但子查询select(flag)from(flag)返Error!(表名或过滤问题)

## 弯路 / 陷阱

真值方向已探明,需确认表名,时间到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
