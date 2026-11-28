# 20261123 RE · [NewStarCTF 公开赛赛道]FindME

## 题目

- 来源：PCHAL-2026-4858（Easy）
- 题型：RE

## 信号

Where is my gift+Wrong Length

## 突破口

wp同款位运算逆推:异或右移17→异或0x2022→拆4字节ascii

## 弯路 / 陷阱

dword_5020数组在wp里

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
