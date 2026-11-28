# 20261118 CRYPTO · [NewStarCTF 2023 公开赛道]last_signin

## 题目

- 来源：PCHAL-2026-3834（Easy）
- 题型：CRYPTO

## 信号

gift=p&(2^923-2^101),已知p中间822位

## 突破口

双变量Coppersmith高低各101位未知,fpylll LLL未收敛

## 弯路 / 陷阱

无sage,手写resultant求根慢,昨天已卡今天不重复死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
