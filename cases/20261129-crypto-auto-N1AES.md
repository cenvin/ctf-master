# 20261129 CRYPTO · N1AES

## 题目

- 来源：PCHAL-2026-2295（Easy）
- 题型：CRYPTO

## 信号

题面给出完整自定义 AES 源码与密钥 THEAESPARTN1BOOK 和密文

## 突破口

移植到 Python3，求 modified MixColumns 矩阵的 GF 逆矩阵，逆 shift/sub/add round key 解密

## 弯路 / 陷阱

xtime 用的是 ^99 而非标准 ^0x1b，必须按题面复现，不能套标准 AES

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
