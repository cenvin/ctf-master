# 20261123 RE · [DASCTF八月挑战赛]py

## 题目

- 来源：PCHAL-2026-4814（Easy）
- 题型：RE

## 信号

PyInstaller py2.7打包,pyinstxtractor提取+xdis反汇编

## 突破口

encode=(ord^32)+31,逆得chr((ord-31)^32)直接出flag

## 弯路 / 陷阱

陷阱:uncompyle6反编译py2崩,改用xdis看字节码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
