# 20261127 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

JPEG尾部藏加密ZIP含mp4+jpg,注释Wings_of_freedom

## 突破口

外层jpg=zip内jpg同为58841字节,疑已知明文攻击

## 弯路 / 陷阱

bkcrack对deflate流跑满240s未出key,缺匹配压缩流的工具/思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
