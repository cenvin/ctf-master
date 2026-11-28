# 20261116 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]1z_RSA

## 题目

- 来源：PCHAL-2026-3878（Easy）
- 题型：CRYPTO

## 信号

py给n/M/l/c且e=3,PQ=int(str(p<<120)+str(q))

## 突破口

枚举p/q十进制位数分解n→PQ/QP→PP/QQ得N,gcd(3,φ)=3用nthroot_mod求3次根+M筛

## 弯路 / 陷阱

误判需Coppersmith;m<N且N可分解,直接开3次根即可,M仅用于筛候选

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
