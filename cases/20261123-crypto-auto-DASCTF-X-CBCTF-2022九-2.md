# 20261123 CRYPTO · [DASCTF X CBCTF 2022九月挑战赛]easyRSA

## 题目

- 来源：PCHAL-2026-3763（Easy）
- 题型：CRYPTO

## 信号

多素数n=p*q*r,phi偏差n^(2/3),d仅256位

## 突破口

缺三素数Boneh-Durfee格攻击实现

## 弯路 / 陷阱

内置wiener用两素数判别式对三素数永假,手写收敛/半收敛/基数扫描均MISS

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
