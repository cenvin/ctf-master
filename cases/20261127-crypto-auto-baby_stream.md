# 20261127 CRYPTO · baby_stream

## 题目

- 来源：PCHAL-2026-3497（Easy）
- 题型：CRYPTO

## 信号

g[i]=gen(nonce+i)%307且只mod307

## 突破口

用flag{前5字符反推nonce%307=16还原keystream

## 弯路 / 陷阱

id(gen)不可预测但取模后可枚举

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
