# 20261116 RE · [NewStarCTF 2023 公开赛道]Endian

## 题目

- 来源：PCHAL-2026-4907（Easy）
- 题型：RE

## 信号

小端序,array5个dword存flag分5段

## 突破口

每段xor0x12345678后按little转4字节拼接

## 弯路 / 陷阱

从ELF.rodata偏移读array真实值验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
