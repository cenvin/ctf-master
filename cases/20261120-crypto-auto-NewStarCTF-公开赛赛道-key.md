# 20261120 CRYPTO · [NewStarCTF 公开赛赛道]keyExchange

## 题目

- 来源：PCHAL-2026-3778（Easy）
- 题型：CRYPTO

## 信号

DH密钥交换,给了p,g=3,我方私钥a,师傅公钥gb,AES-ECB加密

## 突破口

直接shared=pow(gb,a,p),md5(str(shared))作key解密

## 弯路 / 陷阱

库命中DH套路但本题无需Pohlig-Hellman,有私钥直接算共享密钥

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
