# 20261116 CRYPTO · [INSHack2019]Yet Another RSA Challenge - Part 1

## 题目

- 来源：PCHAL-2026-1112（Easy）
- 题型：CRYPTO

## 信号

源码p.replace('9F','FC')泄露近似p，输出N/p'/c三行

## 突破口

枚举4处FC子集改回9F，N%p==0找回真p，RSA解密得INSA{}

## 弯路 / 陷阱

rsa_extra纯三参数分解不了4096bitN，须走近似因子恢复

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
