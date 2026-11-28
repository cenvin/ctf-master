# 20261124 RE · [DASCTF X GFCTF 2022十月挑战赛！]pycode

## 题目

- 来源：PCHAL-2026-4880（Easy）
- 题型：RE

## 信号

pycode反汇编逆变换

## 突破口

4字节分组大端转int过extract_number再转回,XOR-移位逐位可逆(inv_rshift高到低/inv_lshift低到高)

## 弯路 / 陷阱

num=89196e63ab5556e7389d2bb44f8e6e06,DASCTF包裹提交accepted

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
