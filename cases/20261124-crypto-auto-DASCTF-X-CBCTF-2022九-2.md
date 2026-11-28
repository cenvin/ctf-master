# 20261124 CRYPTO · [DASCTF X CBCTF 2022九月挑战赛]LittleRSA

## 题目

- 来源：PCHAL-2026-3765（Easy）
- 题型：CRYPTO

## 信号

g=p*inv(s)^2 mod N^2且s仅300位

## 突破口

2x2格[[1,g%N],[0,N]]LLL取短向量得p

## 弯路 / 陷阱

sympy1.14用.lll()非.LLL();flag换DASCTF前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
