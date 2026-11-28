# 20261117 CRYPTO · [DASCTF Sept X 浙江工业大学秋季挑战赛]签到

## 题目

- 来源：PCHAL-2026-3732（Easy）
- 题型：CRYPTO

## 信号

c=pow(m,flaglong,2^256),m奇数

## 突破口

群阶2^255光滑,sympy discrete_log直接求指数

## 弯路 / 陷阱

dlp不在路由表,手写sympy一次命中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
