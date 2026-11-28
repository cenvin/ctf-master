# 20261117 PWN · bjdctf_2020_babystack2

## 题目

- 来源：PCHAL-2026-1967（Easy）
- 题型：PWN

## 信号

长度检查有符号jle≤10但read用size_t

## 突破口

输入-1绕过使read超长,偏移24+ret对齐+backdoor

## 弯路 / 陷阱

陷阱:64位system需ret gadget对齐否则崩溃

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
