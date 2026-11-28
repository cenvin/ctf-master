# 20261113 CRYPTO · [BJDCTF2020]rsa_output

## 题目

- 来源：PCHAL-2026-1089（Easy）
- 题型：CRYPTO

## 信号

同n不同e两密文，扩展欧几里得共模攻击

## 突破口

r3a_C0mmoN_moD@_4ttack

## 弯路 / 陷阱

负指数用pow(c,-x,n)逆元处理

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
