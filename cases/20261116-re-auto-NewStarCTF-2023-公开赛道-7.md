# 20261116 RE · [NewStarCTF 2023 公开赛道]C？C++？

## 题目

- 来源：PCHAL-2026-4913（Easy）
- 题型：RE

## 信号

PE32 .NET程序集，strings只有NEWSTAR提示

## 突破口

dnfile+dncil反汇编Main：5组变换+int35目标数组比对，writeup交叉验证负数下标

## 弯路 / 陷阱

IL操作数栈顺序易误读（rem/xor），需dncil精确还原

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
