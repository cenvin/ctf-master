# 20261113 CRYPTO · [SUCTF2019]MT

## 题目

- 来源：PCHAL-2026-1053（Easy）
- 题型：CRYPTO

## 信号

mt.py里convert是MT19937的tempering四次异或位移,给了transformed_flag的hex

## 突破口

对3个4字节块逆tempering(右19/左17/左9/右13)还原字节再hex拼flag{}

## 弯路 / 陷阱

题名MT易误导成预测随机数;技能库mt19937.py其实有untemper;必须正向convert自校验

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
