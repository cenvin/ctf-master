# 20261121 CRYPTO · baby_RSA

## 题目

- 来源：PCHAL-2026-3498（Easy）
- 题型：CRYPTO

## 信号

P512位Q=next_prime(P+269位),两素接近

## 突破口

gmpy2 Fermat分解a从sqrtN起645万步找到p,q

## 弯路 / 陷阱

库里RSA参数清点先验,确认e=65537标准解密

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
