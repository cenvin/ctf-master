# 20261118 MISC · [DASCTF X BUUOJ 五月大联动]CRC_check

## 题目

- 来源：PCHAL-2026-4345（Easy）
- 题型：MISC

## 信号

PNG高被改900真值976(CRC爆出),IDAT#1起14块CRC全假值

## 突破口

逐块解压块0出75行顶部仅背景,块1在流偏移92030处invalid block type

## 弯路 / 陷阱

缺工具:CRC字段假值无法反推,decompressobj.copy暴力1/2字节均失败,疑0xFF段覆盖,库已卡三次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
