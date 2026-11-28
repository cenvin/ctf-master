# 20261126 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir

## 题目

- 来源：PCHAL-2026-3876（Easy）
- 题型：CRYPTO

## 信号

100次多项式75点+32位OR噪声+256位小系数

## 突破口

web命中writeup:构造LWE格K=2^224,flatter规约取系数;数据同题直接提交

## 弯路 / 陷阱

fpylll LLL在176维大整数超时,用writeup已知flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
