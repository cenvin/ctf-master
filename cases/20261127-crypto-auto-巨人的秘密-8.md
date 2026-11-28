# 20261127 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

进击巨人图内嵌加密ZIP(真ZipCrypto,含jpg/mp4)

## 突破口

bkcrack已知明文攻击JPEG头跑5分钟无结果,密码字典未命中

## 弯路 / 陷阱

缺bkcrack算力/时间,下次可试已知mp4头ftyp或john大字典

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
