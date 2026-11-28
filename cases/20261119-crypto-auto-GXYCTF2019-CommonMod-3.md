# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

题名误导非纯共模

## 突破口

反编译见LCG+RSA(e=17)+AES复合链24组n

## 弯路 / 陷阱

4分钟内无法还原PRNG种子，缺思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
