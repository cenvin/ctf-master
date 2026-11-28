# 20261127 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519隐藏数HNP,泄露sb与B_pri_r高27位

## 突破口

推导出retbar*w=(LS-LR)*2^100+d,但LLL/CVP多法均未恢复w

## 弯路 / 陷阱

缺Sage+gp点乘验证wG==Wpub,卡在格构造

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
