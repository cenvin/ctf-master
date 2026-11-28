# 20261125 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir

## 题目

- 来源：PCHAL-2026-3876（Easy）
- 题型：CRYPTO

## 信号

Shamir带32bit OR噪声/100系数75点/400bit模=LWE

## 突破口

需251维BKZ格恢复小系数,有fpylll但LLL近似因子不足

## 弯路 / 陷阱

无sage/flatter,历史多次LLL超时,4分钟预算放弃

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
