# 20261117 MISC · [ThinkPHP]5.0.23-Rce

## 题目

- 来源：PCHAL-2026-5426（Easy）
- 题型：MISC

## 信号

ThinkPHP5.0.23 RCE需靶机

## 突破口

环境配额被占active_count=1/limit=1,无法startGET新靶机

## 弯路 / 陷阱

平台资源限制非解题问题

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
