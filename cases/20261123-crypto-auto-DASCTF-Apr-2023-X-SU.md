# 20261123 CRYPTO · [DASCTF Apr.2023 X SU战队2023开局之战]【中等】ECC?

## 题目

- 来源：PCHAL-2026-3796（Easy）
- 题型：CRYPTO

## 信号

同点多指数e1e2e3,gcd(e)=1

## 突破口

三点同曲线方程消元gcd(gift)得N求a/b;扩欧线性组合点恢复M

## 弯路 / 陷阱

陷阱:msg_to_point左移8位后i累加,flag已去DASCTF括号

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
