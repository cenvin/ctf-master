# 20261119 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

31条DSA签名KEY=DAS32位即flag

## 突破口

k=b2l(pad(msg)xor KEY),s=(h+x*r)/k

## 弯路 / 陷阱

库命中需解32变量01系统+私钥x,SMT/格超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
