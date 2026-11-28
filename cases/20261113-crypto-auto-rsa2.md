# 20261113 CRYPTO · rsa2

## 题目

- 来源：PCHAL-2026-1026（Easy）
- 题型：CRYPTO

## 信号

e超大→Wiener连分数攻击得d，md5(hex(d))

## 突破口

8159e6c4...

## 弯路 / 陷阱

md5要encode成bytes

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
