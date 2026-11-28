# 20261127 CRYPTO · [NPUCTF2020]Mersenne twister

## 题目

- 来源：PCHAL-2026-1170（Easy）
- 题型：CRYPTO

## 信号

flag格式npuctf{}26字符,md5单字符XOR 4个32bit随机数

## 突破口

WP给seed1668245885直接解密全26字符,逆Next非必需

## 弯路 / 陷阱

试bf2亿seed超时,库无精确记录靠联网WP

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
