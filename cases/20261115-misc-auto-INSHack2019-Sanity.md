# 20261115 MISC · [INSHack2019]Sanity

## 题目

- 来源：PCHAL-2026-0590（Easy）
- 题型：MISC

## 信号

tar解包仅tmp/description.md,内容Welcome!...与明文INSA{Welcome}

## 突破口

签到题,原题INSA{Welcome}按题面要求包flag{}即flag{Welcome}一次True

## 弯路 / 陷阱

平台把赛事前缀INSA{}换成flag{},别直接提交INSA{Welcome}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
