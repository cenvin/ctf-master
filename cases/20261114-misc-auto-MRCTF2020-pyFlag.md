# 20261114 MISC · [MRCTF2020]pyFlag

## 题目

- 来源：PCHAL-2026-3957（Easy）
- 题型：MISC

## 信号

三张jpg尾部各有[Secret File Part N:]+zip碎片

## 突破口

按1/2/3拼接asm.zip仍central directory missing,片段可能被交错切割

## 弯路 / 陷阱

缺时间:需按PK头偏移对齐再拼

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
