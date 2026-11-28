# 20261118 MISC · [ThinkPHP]5.0.23-Rce

## 题目

- 来源：PCHAL-2026-5426（Easy）
- 题型：MISC

## 信号

vulhub ThinkPHP5.0.23 RCE,靶机确认PHP7.2

## 突破口

invokefunction payload均返回System Error,疑似路由需/public或版本差异

## 弯路 / 陷阱

缺有效RCE触发,时间到不死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
