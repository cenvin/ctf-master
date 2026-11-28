# 20261119 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

k=b2l(pad(msg)xorKEY),KEY为32位DAS字符串即flag

## 突破口

线性化后需解32变量0/1系统+私钥x,可SMT/格但超预算

## 弯路 / 陷阱

无sage无z3,纯sympy方程系统难解,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
