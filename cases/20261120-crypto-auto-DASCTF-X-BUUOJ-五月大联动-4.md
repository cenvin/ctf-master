# 20261120 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC相关消息delta已知e137,库精确命中

## 突破口

flint合数模divmod+自写多项式Euclid求gcd(φe-cψe²,平移delta),root>>8得flag

## 弯路 / 陷阱

flint.gcd要求素数模会报错,需用python3.12的flint自写poly_gcd

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
