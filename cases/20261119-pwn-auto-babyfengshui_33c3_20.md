# 20261119 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆风水UAF,free@got=804b010/puts@got=804b024

## 突破口

缺时间+缺完整EXP:剩余8分钟需留收尾,UAF改desc指针leak libc再改free@got为system链长,库卡多次

## 弯路 / 陷阱

跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
