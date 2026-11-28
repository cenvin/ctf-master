# 20261118 CRYPTO · [Dest0g3 520迎新赛]ezStream

## 题目

- 来源：PCHAL-2026-3752（Easy）
- 题型：CRYPTO

## 信号

LCG只给seed高16位(state>>16)

## 突破口

爆破低16位0..65535,用state2校验唯一确定seed再续生成密钥流xor

## 弯路 / 陷阱

3个候选里靠flag头Dest0g3{筛出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
