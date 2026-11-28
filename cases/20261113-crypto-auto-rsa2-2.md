# 20261113 CRYPTO · rsa2

## 题目

- 来源：PCHAL-2026-1026（Easy）
- 题型：CRYPTO

## 信号

e巨大→Wiener连分数求小d

## 突破口

md5(hex(d)+L)模拟py2长整型L后缀

## 弯路 / 陷阱

py3直接hex(d)会错，浪费4次attempt

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
