# 20261127 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

tar内flag.txt是base64套娃串,逐层base64/gzip/hex交替到第10层

## 突破口

解到第10层0x18开头LZMA raw流卡住

## 弯路 / 陷阱

缺LZMA raw解压工具,时间到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
