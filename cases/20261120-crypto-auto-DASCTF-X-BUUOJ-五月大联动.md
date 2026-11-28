# 20261120 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC相关消息e137,delta已知,a/b/n/c1/c2全给

## 突破口

库4次命中Franklin-Reiter除法多项式GCD

## 弯路 / 陷阱

本机无sage;python3.12有flint0.9.0可试,缺现成EC除法多项式实现,超4分钟铁律

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
