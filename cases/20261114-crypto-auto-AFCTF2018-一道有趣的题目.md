# 20261114 CRYPTO · [AFCTF2018]一道有趣的题目

## 题目

- 来源：PCHAL-2026-1078（Easy）
- 题型：CRYPTO

## 信号

变步长异或,space随明文奇偶±1

## 突破口

手推/simple模拟unsat,z3精确分支语义+afctf{前缀约束即解

## 弯路 / 陷阱

cipherText[i]=p[i]^p[i+space],i+space==L-1走else分支易错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
