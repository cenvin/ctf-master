# 20261116 CRYPTO · [V&N2020 公开赛]Fast

## 题目

- 来源：PCHAL-2026-3844（Easy）
- 题型：CRYPTO

## 信号

Okamoto-Uchiyama变体,g1=g^(r(p-1))故g1≡1 mod p

## 突破口

费马小定理使gcd(g1-1,N)=p分解N

## 弯路 / 陷阱

单独c1%p乱码,须按decrypt原文用c1%p与c2%q做完整CRT才得flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
