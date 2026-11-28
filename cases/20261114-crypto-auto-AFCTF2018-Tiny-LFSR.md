# 20261114 CRYPTO · [AFCTF2018]Tiny LFSR

## 题目

- 来源：PCHAL-2026-1067（Easy）
- 题型：CRYPTO

## 信号

有明文对Plain.txt+cipher.txt可求104字节密钥流

## 突破口

已知流反解LFSR64位状态(z3按mask抽bit)再生成全流

## 弯路 / 陷阱

flag在文末,前期只看前104字节会以为解密失败

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
