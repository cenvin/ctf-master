# 20261114 RE · equation

## 题目

- 来源：PCHAL-2026-0626（Easy）
- 题型：RE

## 信号

equation.html里是jjencode/JSFuck,flag长0x2a=42

## 突破口

42个&&条件恰好42变量,用node把l[expr]换成X<idx>,右侧JSFuck求值,再丢z3

## 弯路 / 陷阱

不化简JSFuck而是直接符号化索引,避免手算表达式

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
