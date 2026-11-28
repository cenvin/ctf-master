# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]Small d

## 题目

- 来源：PCHAL-2026-3803（Easy）
- 题型：CRYPTO

## 信号

d为32位素数,题面Wiener人名提示

## 突破口

rsa_attacks.py三参数一键wiener,连分数求d=2357048593

## 弯路 / 陷阱

rsa_extra.py不含wiener会报未分解,要换兜底脚本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
