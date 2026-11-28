# 20261120 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位堆风水UAF,库6条全卡需leak libc改free@got

## 突破口

target start报409环境配额限制

## 弯路 / 陷阱

本机无pwntools,旧靶机URL=None,缺工具缺环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
