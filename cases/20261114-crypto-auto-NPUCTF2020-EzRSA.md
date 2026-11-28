# 20261114 CRYPTO · [NPUCTF2020]EzRSA

## 题目

- 来源：PCHAL-2026-1173（Easy）
- 题型：CRYPTO

## 信号

n+gift=lcm(p-1,q-1)+e=54722+c

## 突破口

t=e/2与gift互质,d为t模gift逆元,c^d=m^2开方得m

## 弯路 / 陷阱

rsa_extra三参数未分解,须用额外gift,前缀改flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
