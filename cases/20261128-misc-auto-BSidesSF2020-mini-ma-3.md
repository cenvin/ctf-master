# 20261128 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

套娃tar:flag.txt多层base64/gzip/hex/b32/oct/hexlist/b85

## 突破口

解到第7层二进制0x18 0x50卡住,非标准编码

## 弯路 / 陷阱

案例称末层单表替换未破解,缺精确链还原+subst参数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
