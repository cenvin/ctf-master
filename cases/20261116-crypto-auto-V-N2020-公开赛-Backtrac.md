# 20261116 CRYPTO · [V&N2020 公开赛]Backtrace

## 题目

- 来源：PCHAL-2026-3842（Easy）
- 题型：CRYPTO

## 信号

1000个getrandbits(32)输出+MT19937

## 突破口

untemper取624个连续字为cur,自写twist逆推pre,pre[244:248]即flag4数

## 弯路 / 陷阱

陷阱:需先校验temper逆运算一致,解法无现成脚本手写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
