# 20261119 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC相关消息攻击delta=7309467973885,e=137,a,b,n及c1c2已知

## 突破口

读库精确命中Franklin-Reiter需除法多项式GCD(x^e-c1,(x+delta)^e-c2)mod合数n

## 弯路 / 陷阱

缺工具:无sage,python-flint在3.12而run用3.11,sympy无法合数环GCD,库已卡三次不重复

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
