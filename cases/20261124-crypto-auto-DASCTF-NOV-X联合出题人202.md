# 20261124 CRYPTO · [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]LLLCCCGGG

## 题目

- 来源：PCHAL-2026-3789（Easy）
- 题型：CRYPTO

## 信号

LCG输出给10项+子集和m

## 突破口

二阶LCG差分gcd恢复n/a/b反推seed,再fpylll LLL解151维子集和得key

## 弯路 / 陷阱

陷阱:key非字面星号,二次LCG要用output.txt给的256位a/b/c非恢复的300位参数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
