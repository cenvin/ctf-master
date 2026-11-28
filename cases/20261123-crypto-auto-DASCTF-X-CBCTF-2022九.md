# 20261123 CRYPTO · [DASCTF X CBCTF 2022九月挑战赛]easyRSA

## 题目

- 来源：PCHAL-2026-3763（Easy）
- 题型：CRYPTO

## 信号

三素数n=pqr,d仅256位,e巨大

## 突破口

试rsa_attacks全攻击/Wiener连分数/半收敛均失败

## 弯路 / 陷阱

缺多素数格攻击(Coppersmith)工具,

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
