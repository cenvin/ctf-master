# 20261126 RE · MySignature

## 题目

- 来源：PCHAL-2026-0979（Easy）
- 题型：RE

## 信号

32位PE LCG签名校验:种子=MZ头,20个WORD,result=word*seed,seed=word^(result>>16),比对0x404000目标

## 突破口

已逆出算法和目标数组,整除反解word非ASCII

## 弯路 / 陷阱

缺时间:种子/乘积符号细节未对齐,提交前预算耗尽

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
