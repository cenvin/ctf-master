# 20261116 RE · [NewStarCTF 2023 公开赛道]PZthon

## 题目

- 来源：PCHAL-2026-4912（Easy）
- 题型：RE

## 信号

PyInstaller包,pyinstxtractor-ng解出PZthon.pyc

## 突破口

主逻辑:输入每字节^21对比enc数组,反x即flag

## 弯路 / 陷阱

陷阱:py3.9 pyc,decompyle3不支持,用xdis反汇编足够

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
