# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

Java类逆向出e=17/24组互质模数+Random种子

## 突破口

old.txt恢复Random种子重放AES密钥,CRT+开17次方得m,GF(2^256)解K^2=m线性方程逆出flag

## 弯路 / 陷阱

平方根gf_mul幂运算失败,改用高斯消元解线性方程

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
