# 20261128 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519类HNP,leak高100位,LLL恢复w

## 突破口

gp算出n=2^127,构造格但CVP/Babai/Kannan均没收敛

## 弯路 / 陷阱

缺sage与精确HNP格调参,非缺工具是缺时间调参

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
