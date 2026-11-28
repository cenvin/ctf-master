# 20261114 CRYPTO · [AFCTF2018]One Secret, Two encryption

## 题目

- 来源：PCHAL-2026-1079（Easy）
- 题型：CRYPTO

## 信号

两公钥n不同+两密文;题面素数偷懒暗示共享素数

## 突破口

gcd(n1,n2)得1024bit共享p,构造私钥PKCS1_v1_5解密得afctf{...}换flag{}前缀

## 弯路 / 陷阱

先误判共模解密乱码;密文是raw非hex;curl写目录失败改Python下载

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
