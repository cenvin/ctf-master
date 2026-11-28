# 20261115 CRYPTO · [De1CTF2019]babyrsa

## 题目

- 来源：PCHAL-2026-1049（Easy）
- 题型：CRYPTO

## 信号

babyrsa.py给4组p^4=c(Hastad)、ce1=e1^42、n3=q1p*q1q、c1=flag^e1 mod p*q1

## 突破口

Hastad求p;rsa_attacks用fermat分解n3得q1;iroot42得e1;模q1侧gcd=2 Tonelli开平方验证c1

## 弯路 / 陷阱

e1偶数含7因子与phi共享致直接求逆失败;n2 fermat失败求不出e2;平台中途503维护

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
