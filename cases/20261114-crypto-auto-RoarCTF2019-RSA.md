# 20261114 CRYPTO · [RoarCTF2019]RSA

## 题目

- 来源：PCHAL-2026-1051（Easy）
- 题型：CRYPTO

## 信号

题面A=B^2019+y^316+(y+1)/x，p=next_prime(z*x*y),q=next_prime(z)，620字符文本

## 突破口

枚举小整数命中x=2,y=83,B=1还原A；q≈isqrt(n/xy)附近枚举素数分解n，65537解密得RoarCTF{...}

## 弯路 / 陷阱

iroot(A,316)被B^2019项带偏致x错；rsa_extra三参数不分解；答案须去RoarCTF前缀包flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
