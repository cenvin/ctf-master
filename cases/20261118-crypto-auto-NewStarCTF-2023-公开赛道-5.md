# 20261118 CRYPTO · [NewStarCTF 2023 公开赛道]last_signin

## 题目

- 来源：PCHAL-2026-3834（Easy）
- 题型：CRYPTO

## 信号

给p高923位低101位未知提示coppersmith

## 突破口

判定为已知高位单变量Coppersmith,p0=p>>101,a0=p0<<101

## 弯路 / 陷阱

缺精度足够的格实现,fpylll LLL求根量级对(约2^101)但N%p!=0,试GCD/numpy/real_roots均未命中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
