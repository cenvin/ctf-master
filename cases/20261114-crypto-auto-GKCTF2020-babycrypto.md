# 20261114 CRYPTO · [GKCTF2020]babycrypto

## 题目

- 来源：PCHAL-2026-3713（Easy）
- 题型：CRYPTO

## 信号

n/e/enc+p>>128<<128(p高896位已知)

## 突破口

手写Coppersmith:sympy LLL构格+多项式GCD求根恢复p低128位

## 弯路 / 陷阱

rsa_extra/rsa_attacks不支持高位已知,无sage/fpylll须自建LLL

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
