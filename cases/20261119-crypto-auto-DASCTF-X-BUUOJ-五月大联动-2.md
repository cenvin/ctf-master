# 20261119 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC相关消息攻击delta已知e=137

## 突破口

库精确命中需sage除法多项式GCD做Franklin-Reiter

## 弯路 / 陷阱

无sage，flint装到python3.12而run用3.11，缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
