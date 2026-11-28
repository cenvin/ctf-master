# 20261118 CRYPTO · [DASCTF Apr.2023 X SU战队2023开局之战]【简单】sign1n

## 题目

- 来源：PCHAL-2026-3797（Easy）
- 题型：CRYPTO

## 信号

WHATF=d^3+3 mod phi,ed≡1

## 突破口

K=e^3(WHATF-3)-1是phi倍数,分解n后盲签名逆推flag

## 弯路 / 陷阱

正则n=误匹配sign值取错N

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
