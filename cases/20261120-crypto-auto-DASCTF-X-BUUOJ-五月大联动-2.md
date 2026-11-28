# 20261120 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

ECC上e倍点仅给x坐标,两明文x差delta已知,e=137

## 突破口

库6次命中Franklin-Reiter除法多项式GCD,但环境无sage且无现成ECC脚本

## 弯路 / 陷阱

纯sympy实现约1.9万次多项式GCD远超单题4分钟,缺工具,别死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
