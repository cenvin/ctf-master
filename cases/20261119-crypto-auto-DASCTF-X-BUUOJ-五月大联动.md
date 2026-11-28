# 20261119 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC上RelatedMessage,delta已知e=137

## 突破口

需sage除法多项式GCD做椭圆曲线Franklin-Reiter

## 弯路 / 陷阱

本机无sage,sympy无法在Zmod合数上做除法多项式,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
