# 20261125 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZshamir

## 题目

- 来源：PCHAL-2026-3876（Easy）
- 题型：CRYPTO

## 信号

20MB JPG图种FFD9后真加密ZIP(bkcrack flag=0x9)

## 突破口

库内5条均卡bkcrack已知明文攻击40+字节Z值几十万超时

## 弯路 / 陷阱

mp4/jpg均deflate加密,弱口令不中,4分钟预算不够

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
