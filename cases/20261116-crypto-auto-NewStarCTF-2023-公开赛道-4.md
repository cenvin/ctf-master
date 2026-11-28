# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]Caesar's Secert

## 题目

- 来源：PCHAL-2026-3804（Easy）
- 题型：CRYPTO

## 信号

密文kqfl{...}含大括号数字撇号,题名Caesar's Secert

## 突破口

ROT全枚举k=21出flag,run_crypto.py编码链亦自动提取

## 弯路 / 陷阱

数字撇号大括号不参与移位,别只试ROT13

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
