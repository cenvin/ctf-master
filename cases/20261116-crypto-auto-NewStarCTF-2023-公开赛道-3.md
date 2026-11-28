# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]Rabin's RSA

## 题目

- 来源：PCHAL-2026-3821（Easy）
- 题型：CRYPTO

## 信号

e=2且p,q≡3mod4，n/c在注释里

## 突破口

sympy分解n后Rabin四根CRT挑可读明文

## 弯路 / 陷阱

rsa_extra对e=2报未分解，别当标准RSA

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
