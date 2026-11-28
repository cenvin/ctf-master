# 20261128 MISC · [struts2]s2-001

## 题目

- 来源：PCHAL-2026-5429（Easy）
- 题型：MISC

## 信号

Struts2 s2-001 OGNL注入靶机

## 突破口

已确认%{\"TEST123\"}回显执行,但ProcessBuilder输出流未回显

## 弯路 / 陷阱

陷阱:Java8无readAllBytes,Scanner/Reader均返回空,需writer写response;缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
