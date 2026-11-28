# 20261124 WEB · [NewStarCTF 公开赛赛道]IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

include(seed.php)后mt_srand固定种子,Hint给mt_rand()需POST guess匹配md5(mt_rand())再GET file含NewStar不含base/..

## 突破口

flag在flag.php

## 弯路 / 陷阱

缺工具:mt_rand种子预测需php_mt_seed,剩时不足

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
