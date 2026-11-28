# 20261125 RE · [NewStarCTF 公开赛赛道]Zzzzzz3333

## 题目

- 来源：PCHAL-2026-4864（Easy）
- 题型：RE

## 信号

exe题面System of equations,strings无明文flag只有垃圾字节

## 突破口

反汇编见多组imul常数+add线性组合(4变量方程组),需完整提取系数用z3解

## 弯路 / 陷阱

缺时间:4分钟不够逆向多方程,angr不可用,未解出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
