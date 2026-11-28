# 20261125 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir

## 题目

- 来源：PCHAL-2026-3876（Easy）
- 题型：CRYPTO

## 信号

Shamir100系数75点低32位OR噪声=LWE

## 突破口

selftest证明格可恢复除常数项外全部系数且key用coefficient[1:]恰好避开常数项→方法可行

## 弯路 / 陷阱

251维fpylll LLL跑500秒超时需flatter/BKZ+更优权重,本环境算力不足

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
