# 20261116 CRYPTO · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]GeneratePrime

## 题目

- 来源：PCHAL-2026-3839（Easy）
- 题型：CRYPTO

## 信号

q=Φ5(p)=1+p+..+p^4, n=pqr

## 突破口

商环Z_n[x]/(随机5次多项式)算g^n,一次项系数gcd(n)得p

## 弯路 / 陷阱

网上查writeup确认商环 trick,纯python实现LLL替代

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
