# 20261116 CRYPTO · [watevrCTF 2019]Swedish RSA

## 题目

- 来源：PCHAL-2026-1093（Easy）
- 题型：CRYPTO

## 信号

GF(p)[y]多项式环RSA, N=P*Q不可约

## 突破口

sympy factor_list分解, phi=(p^dP-1)(p^dQ-1)商环解密

## 弯路 / 陷阱

解析poly漏了*y一次项(无^),导致多因子假分解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
