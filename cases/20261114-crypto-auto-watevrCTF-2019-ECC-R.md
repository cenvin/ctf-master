# 20261114 CRYPTO · [watevrCTF 2019]ECC-RSA

## 题目

- 来源：PCHAL-2026-1095（Easy）
- 题型：CRYPTO

## 信号

P521曲线RSA:p/q为sG的x/y坐标

## 突破口

q^2=p^3-3p+b mod M代n/p得五次方程,sympy GF分解取根

## 弯路 / 陷阱

勿把Gx误当Q.x

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
