# 20261119 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

31条DSA签名,k=b2l(pad(msg)^KEY),KEY32位DAS字符即flag

## 突破口

线性化96个one-hot变量+z3解私钥x

## 弯路 / 陷阱

库精确命中但标注超预算,z3 BitVec/Int版150秒未出解,缺算力

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
