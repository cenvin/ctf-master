# 20261123 CRYPTO · [DASCTF 2023 & 0X401七月暑期挑战赛]ezAlgebra

## 题目

- 来源：PCHAL-2026-3801（Easy）
- 题型：CRYPTO

## 信号

c1展开得f(t)=Σt^i+1997-c1≡0 mod p，t仅32位→Coppersmith

## 突破口

fpylll跑m=3~6格LLL，短向量gcd/高精度nroots均未命中t

## 弯路 / 陷阱

缺思路：格构造或求根有误；另需从c2/c3消去m求q，512位半素数分解受阻

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
