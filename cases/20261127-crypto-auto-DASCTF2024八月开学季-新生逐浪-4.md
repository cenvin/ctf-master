# 20261127 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519非标准基点G,LS仅27位说明n=G.order()远小于l,须实算点阶

## 突破口

试LLL-HNP/CRT消去w,因n取错全失败

## 弯路 / 陷阱

缺Sage,浮点Babai精度不足,应先算n=G.order()

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
