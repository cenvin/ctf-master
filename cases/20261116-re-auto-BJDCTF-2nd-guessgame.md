# 20261116 RE · [BJDCTF 2nd]guessgame

## 题目

- 来源：PCHAL-2026-4790（Easy）
- 题型：RE

## 信号

64位PE,strings直接可见BJD{S1mple_ReV3r5e_W1th_0D_0r_IDA}与源码名guessgame.c

## 突破口

明文flag无需逆向,按平台惯例把BJD{}换成flag{}提交一次命中

## 弯路 / 陷阱

题面写建议用flag{}包上,直接交BJD{}原式可能被拒

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
