# 20261120 PWN · cmcc_simplerop

## 题目

- 来源：PCHAL-2026-3030（Easy）
- 题型：PWN

## 信号

32位simplerop有canary+fgets,需泄漏canary再ret2libc

## 突破口

pwntools刚装好但利用链长

## 弯路 / 陷阱

4分钟铁律内难完成,缺libc

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
