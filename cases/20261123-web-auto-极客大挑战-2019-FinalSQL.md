# 20261123 WEB · [极客大挑战 2019]FinalSQL

## 题目

- 来源：PCHAL-2026-1314（Easy）
- 题型：WEB

## 信号

读库命中:极客大挑战FinalSQL search.php?id盲注,真=NO!Not this/假=ERROR!!!,WAF拦and/or/substr

## 突破口

start报ERR409平台槽位active_count=1/limit=1被前题靶机占用

## 弯路 / 陷阱

按铁律ERR不重试,时间不足释放槽位+盲注,跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
