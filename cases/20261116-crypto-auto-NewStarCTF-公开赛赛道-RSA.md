# 20261116 CRYPTO · [NewStarCTF 公开赛赛道]RSA_begin

## 题目

- 来源：PCHAL-2026-3769（Easy）
- 题型：CRYPTO

## 信号

5关RSA:L1给pq,L2需分解n,L3 e=3,L4小d,L5 p²q给hint=d^e

## 突破口

factordb拿L2因子,Wiener连分数得L4的d,gcd(e^e·hint-1,n)恢复p解L5,拼5段

## 弯路 / 陷阱

L3的m^3<n直接开立方;L5解密指数用φ=p(p-1)(q-1)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
