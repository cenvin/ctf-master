# 20261125 WEB · [NewStarCTF 公开赛赛道]IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

文件包含+mt_srand,源码公开Hint首个mt_rand=1219893521,需php_mt_seed反推种子算第二随机数POST guess

## 突破口

无php/php_mt_seed,C暴力30亿种子未命中(可能seed更大或PHP MT实现差异)

## 弯路 / 陷阱

缺工具php_mt_seed,filter读flag链条超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
