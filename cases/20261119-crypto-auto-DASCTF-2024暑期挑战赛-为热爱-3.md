# 20261119 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

DSA签名k=xor(pad(msg),KEY32位DAS)即flag,库精确命中线性化

## 突破口

z3消元私钥x:签名两两消元建KEY字节约束,BitVec版后台求解中

## 弯路 / 陷阱

纯Int大数取模z3返回unknown超90s,BitVec版待验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
