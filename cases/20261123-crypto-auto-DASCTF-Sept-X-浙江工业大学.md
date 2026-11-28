# 20261123 CRYPTO · [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_pow

## 题目

- 来源：PCHAL-2026-3734（Easy）
- 题型：CRYPTO

## 信号

n=p^4q,hint1=d mod(p-1)

## 突破口

e*hint1-1枚举k整除求512位素p;m=c^hint1 mod p

## 弯路 / 陷阱

注释三值标签错位:c(4892bit实为hint2),hint2(2558bit才是真密文)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
