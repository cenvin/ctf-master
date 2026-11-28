# 20261118 MISC · [DASCTF X BUUOJ 五月大联动]CRC_check

## 题目

- 来源：PCHAL-2026-4345（Easy）
- 题型：MISC

## 信号

PNG题名CRC_check,IHDR高被改为900真值976

## 突破口

CRC爆破得H=976,IDAT1 CRC正常但#2起全BAD,zlib流92030字节处损坏

## 弯路 / 陷阱

缺CRC反推被改字节的工具,单题超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
