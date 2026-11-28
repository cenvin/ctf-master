# 20261127 CRYPTO · [NewStarCTF 公开赛赛道]Prof. Shamir's Secret

## 题目

- 来源：PCHAL-2026-3777（Easy）
- 题型：CRYPTO

## 信号

4个(x,poly(x))点+2048bit n,3次多项式系数含flag

## 突破口

纯拉格朗日插值f(0)=d即得flag,无需sage

## 弯路 / 陷阱

题面提示插值,库无精确记录

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
