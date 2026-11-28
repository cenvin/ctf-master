# 20261126 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

巨人的秘密

## 突破口

JPEG尾藏ZIP(自由之翼/进击巨人),ZipCrypto加密

## 弯路 / 陷阱

明文是deflate压缩流非原始JPEG头,拿JPEG头做bkcrack已知明文必失败;应先raw-deflate压缩封面图再取明文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
