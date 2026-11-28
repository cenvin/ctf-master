# 20261125 WEB · IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

文件包含+mt_srand种子爆破,源码公开Hint给首个mt_rand

## 突破口

需php_mt_seed反推种子算第二个随机数POST guess

## 弯路 / 陷阱

缺php/php_mt_seed工具,filter读flag链条超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
