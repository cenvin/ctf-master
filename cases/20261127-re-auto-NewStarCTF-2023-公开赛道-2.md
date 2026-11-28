# 20261127 RE · [NewStarCTF 2023 公开赛道]AndroNative

## 题目

- 来源：PCHAL-2026-4925（Easy）
- 题型：RE

## 信号

libnative-test.so的encode:rol3(key^T[input])+自定义base64表

## 突破口

key=deadbeef,表256字节相邻交换,解54字节

## 弯路 / 陷阱

flag{I_hate_le333ekk_asd213sadlgajaieo2sa_this_is_s0?}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
