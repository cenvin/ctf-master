# 20261123 WEB · [De1CTF 2019]SSRF Me

## 题目

- 来源：PCHAL-2026-1243（Easy）
- 题型：WEB

## 信号

读库命中:De1CTF SSRF Me源码在GitHub,靶机env=1

## 突破口

平台槽位active_count=1/limit=1被前题靶机占用,start必报ERR409

## 弯路 / 陷阱

按铁律ERR不重试,剩约3分钟不足释放槽位+SSRF利用,跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
