# 20261120 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS即flag

## 突破口

库6次命中线性化消x解96个0/1变量

## 弯路 / 陷阱

本机有z3/fpylll但缺结构化HNP格构造,z3曾95秒unknown超4分钟,缺思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
