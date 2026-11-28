# 20261122 CRYPTO · [DASCTF2022.07赋能赛]NTRURSA

## 题目

- 来源：PCHAL-2026-3760（Easy）
- 题型：CRYPTO

## 信号

task.sage暴露h=g1/f与多项式RSA

## 突破口

分解GF(p2)上N求d恢复h,LLL格求f/g1,枚举低20位异或还原g分解n

## 弯路 / 陷阱

gf_pow_mod须用high-first系数顺序

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
