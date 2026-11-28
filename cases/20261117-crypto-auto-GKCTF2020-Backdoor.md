# 20261117 CRYPTO · [GKCTF2020]Backdoor

## 题目

- 来源：PCHAL-2026-3715（Easy）
- 题型：CRYPTO

## 信号

pub.pem+flag.enc经典RSA,题面p=k*M+65537^a%M提示后门多素因子

## 突破口

路由表rsa_extra.py--factordb直接分解n得p q解出

## 弯路 / 陷阱

先验证c<n避免参数错误

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
