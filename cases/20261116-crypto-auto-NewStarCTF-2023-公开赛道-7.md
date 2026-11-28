# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]RSA Variation II

## 题目

- 来源：PCHAL-2026-3829（Easy）
- 题型：CRYPTO

## 信号

Schmidt-Samoa N=p^2q 且直接给了d

## 突破口

gcd(2^(ed-1)-1,N)=pq, p=N//gcd

## 弯路 / 陷阱

c^d解密在mod p^2分量不可逆,须CRT(m mod p, m mod q)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
