# 20261119 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

33C3 babyfengshui 32位堆风水UAF改desc指针

## 突破口

库已探明free@got=804b010/puts@got=804b024需leak libc,6条历史全卡完整EXP

## 弯路 / 陷阱

本机无pwntools,SSL9999调试超预算,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
