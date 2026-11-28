# 20261116 CRYPTO · [MRCTF2020]babyRSA

## 题目

- 来源：PCHAL-2026-1147（Easy）
- 题型：CRYPTO

## 信号

babyRSA源码:17连续素数乘积n,factor=p^65537 mod n,给P[9]

## 突破口

由P[9]前后推17素数逐素数开e次根+CRT还原p,Q=pow(sub_Q,Q_2,Q_1)

## 弯路 / 陷阱

p(1024位)<n无需处理多解;提交用flag{}非MRCTF{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
