# 20261114 CRYPTO · [NewStarCTF 2023 公开赛道]babyencoding

## 题目

- 来源：PCHAL-2026-3810（Easy）
- 题型：CRYPTO

## 信号

三段分别 base64/base32/uuencode

## 突破口

第三段反引号当0、'='为uu长度位

## 弯路 / 陷阱

先猜base85浪费一轮

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
