# 20261115 CRYPTO · [WUSTCTF2020]dp_leaking_1s_very_d@angerous

## 题目

- 来源：PCHAL-2026-1151（Easy）
- 题型：CRYPTO

## 信号

附件给e=65537及n,c,dp四参数,题名dp_leaking

## 突破口

路由命中rsa_extra.py --dp,k=3748反推p/q/d,m=wctf2020{dp_leaking...}

## 弯路 / 陷阱

壳wctf2020须换成flag{}再交,原串会判错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
