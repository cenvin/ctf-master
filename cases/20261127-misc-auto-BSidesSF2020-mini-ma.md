# 20261127 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

多层套娃flag.txt是Python bytes repr

## 突破口

解10层b64/gzip/hex后遇51360字节非标准数据

## 弯路 / 陷阱

缺思路:层间是混合编码且末层非标准,读库无同类

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
