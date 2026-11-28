# 20261118 CRYPTO · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFactor

## 题目

- 来源：PCHAL-2026-3838（Easy）
- 题型：CRYPTO

## 信号

n=pq,p/q=x²+t1y²(t1=39041),enc=pow(64901,m^flag,p)

## 突破口

需Gauss二次型归约分解+解DLP,无Sage/PARI现成脚本

## 弯路 / 陷阱

Fermat/平方结构/小因子全失败,库仅平方和Cornacchia案例

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
