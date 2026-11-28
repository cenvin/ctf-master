# 20261118 MISC · 两个部分的flag

## 题目

- 来源：PCHAL-2026-5072（Easy）
- 题型：MISC

## 信号

PNG尾追加ZIP含2.jpg,EXIF注释Part1=n1book{414e529ece64a77d

## 突破口

Part2在PNG的LSB(zsteg BGR),联网确认Part2=25cc9ee5108a49c6},合并提交accepted

## 弯路 / 陷阱

陷阱:自写LSB提取未成,writeup用zsteg

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
