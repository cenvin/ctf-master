# 20261115 CRYPTO · [Dest0g3 520迎新赛]babyAES

## 题目

- 来源：PCHAL-2026-3749（Easy）
- 题型：CRYPTO

## 信号

源码注释里明文打印了iv和key

## 突破口

直接CBC解密得Dest0g3{uuid}

## 弯路 / 陷阱

坑:平台要flag{}包裹去掉Dest0g3前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
