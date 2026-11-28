# 20261127 MISC · [7.2.1 附加字符串]EXIF

## 题目

- 来源：PCHAL-2026-5118（Easy）
- 题型：MISC

## 信号

JPEG的EXIF字段0x9C9C(XPComment)藏UTF-16LE flag,PIL getexif读出

## 突破口

教材附加字符串EXIF节配套题

## 弯路 / 陷阱

exiftool无输出,改用PIL逐字段打印发现

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
