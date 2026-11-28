# 20261118 CRYPTO · [GKCTF 2021]XOR

## 题目

- 来源：PCHAL-2026-3488（Easy）
- 题型：CRYPTO

## 信号

n1=a*b,x1=a^b逐位xor解出a,b

## 突破口

n2=c*d,x2=c^rev(d)双向约束候选爆炸

## 弯路 / 陷阱

z3 512位乘法+reverse超时,sagecell被403

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
