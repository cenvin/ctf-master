# 20261123 CRYPTO · special_rsa

## 题目

- 来源：PCHAL-2026-3529（Easy）
- 题型：CRYPTO

## 信号

27层RSA链e=113且e²

## 突破口

(p-1)

## 弯路 / 陷阱

factordb分解每层n+gmpy2手写AMM开113次根+CRT按上层密文<上层n筛选回溯

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
