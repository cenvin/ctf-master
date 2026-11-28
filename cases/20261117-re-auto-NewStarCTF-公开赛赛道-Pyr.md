# 20261117 RE · [NewStarCTF 公开赛赛道]Pyre

## 题目

- 来源：PCHAL-2026-4854（Easy）
- 题型：RE

## 信号

PyInstaller打包py3.6,pyinstxtractor解出pyre.pyc

## 突破口

uncompyle6反编译得置换表逆推flag

## 弯路 / 陷阱

decompyle3不支持3.6要换uncompyle6

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
