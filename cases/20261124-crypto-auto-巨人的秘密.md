# 20261124 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

20MB JPG图种,FFD9后藏真加密ZIP(自由之翼jpg+进击巨人mp4),flag=0x9真加密

## 突破口

bkcrack用JPEG头已知明文攻击,462645 Z值跑到37%被超时截断

## 弯路 / 陷阱

缺时间:bkcrack需数分钟+,4分钟预算不够;zip_real_crack脚本找错bkcrack路径已发现真实路径/usr/local/bin/bkcrack

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
