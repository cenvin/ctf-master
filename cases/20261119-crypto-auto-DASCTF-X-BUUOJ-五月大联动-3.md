# 20261119 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC相关消息delta已知e137,库精确命中Franklin-Reiter

## 突破口

需除法多项式GCD求gcd(x^e-c1,(x+delta)^e-c2)

## 弯路 / 陷阱

本机无sage,sympy合数模无法除法多项式,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
