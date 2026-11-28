# 20261117 CRYPTO · [CISCN2018]crackme-java

## 题目

- 来源：PCHAL-2026-1077（Easy）
- 题型：CRYPTO

## 信号

ElGamal公钥p/h,c0=2^r,c1=h^r*m

## 突破口

r=Random.nextInt仅32位,BSGS在2^16步求出r=1599939680

## 弯路 / 陷阱

无需解512位DLP直接m=c1*(h^r)^-1 mod p解得base36明文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
