# 20261113 CRYPTO · [BJDCTF2020]RSA

## 题目

- 来源：PCHAL-2026-1085（Easy）
- 题型：CRYPTO

## 信号

pow(294,e,n)爆破得e=52361；已知明文BJD*32差值与n1求gcd得q

## 突破口

BJD{p_is_common_divisor}

## 弯路 / 陷阱

两次n共享q是题眼

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
