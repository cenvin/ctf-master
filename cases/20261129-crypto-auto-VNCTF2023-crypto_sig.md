# 20261129 CRYPTO · [VNCTF2023]crypto_sign_in_2

## 题目

- 来源：PCHAL-2026-2306（Easy）
- 题型：CRYPTO

## 信号

题目给的 special.sbox 实测是 GF(2) 上的仿射变换：s[a^b]==s[a]^s[b]^s[0]

## 突破口

整个 ToyCBC 变成仿射函数 E(X)=A·X^b；用零密钥求 A 的 128 列，借已知 noise/enc2 对求 b，逆 A 后 CBC 解出 flag

## 弯路 / 陷阱

noise 有随机 padding，已知对只能取第二块；第一块的 IV 要从解出的 X0 反推

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
