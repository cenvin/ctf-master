# 20261127 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519形式曲线ECC签名题,10组sb>>100与r>>100泄漏,求B_pri_w解密AES

## 突破口

gp算出n(素数阶cofactor=1),是标准HNP隐藏数问题

## 弯路 / 陷阱

缺sage环境,fpylll格构造/CVP缩放没调对,maxerr远大于界

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
