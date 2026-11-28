# 20261128 CRYPTO · [羊城杯 2020]Simple

## 题目

- 来源：PCHAL-2026-1188（Easy）
- 题型：CRYPTO

## 信号

RSA+DES混合:N/PQ均2048,e1/e2是730位小素数私钥的逆

## 突破口

key=abcdefgh解密_e得t=u^-1,u约512位小素数,需Wiener/Coppersmith恢复u再解e1

## 弯路 / 陷阱

rsa_extra未分解,缺sage Coppersmith小根,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
