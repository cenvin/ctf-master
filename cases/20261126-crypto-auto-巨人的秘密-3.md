# 20261126 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

20MB JPG图种FFD9后真加密ZIP,CRC匹配明文但deflate流难对齐

## 突破口

跑了20/100/993字节JPEG头+InfoZIP/Python压缩流多种bkcrack已知明文攻击均CouldNotFindKeys

## 弯路 / 陷阱

缺原ZIP压缩实现,压缩流字节对不齐,541000Z值全跑完也难;路由表zip_diag/zip_real_crack已试

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
