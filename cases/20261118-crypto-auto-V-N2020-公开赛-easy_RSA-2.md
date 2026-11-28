# 20261118 CRYPTO · [V&N2020 公开赛]easy_RSA

## 题目

- 来源：PCHAL-2026-3845（Easy）
- 题型：CRYPTO

## 信号

p=getprime使p+1由小素数乘积构成

## 突破口

Williams_p+1分解p,由d·q²≡1 mod p²开方得q,r;解密c=m²modr开方

## 弯路 / 陷阱

陷阱:库里此题记成Polybius是错实例,Lucas实现初始位要对全位, Williams要素数高幂次累乘

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
