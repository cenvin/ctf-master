# 20261119 CRYPTO · [DASCTF X BUUOJ 五月大联动]RelatedMessage

## 题目

- 来源：PCHAL-2026-3722（Easy）
- 题型：CRYPTO

## 信号

椭圆曲线e倍点x坐标c1/c2,两明文x差delta已知

## 突破口

Franklin-Reiter:φ_e-cψ_e²以x1为根构造两式求GCD

## 弯路 / 陷阱

e=137致psi次数9384,合数模GCD需O(e^4),flint要求素数模且无Sage,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
