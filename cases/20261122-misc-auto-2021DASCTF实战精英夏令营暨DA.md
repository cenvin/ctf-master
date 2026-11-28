# 20261122 MISC · [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Just a GIF

## 题目

- 来源：PCHAL-2026-4354（Easy）
- 题型：MISC

## 信号

451帧柴犬每11帧循环，库无同类Web查得WP

## 突破口

同位置跨组逐像素diff得9碎片+2顺序图，按3x3布局拼DataMatrix

## 弯路 / 陷阱

缺稳定DataMatrix解码器，pylibdmtx/zxing均未解出，靠公开WP拿到flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
