# 20261116 RE · [ACTF新生赛2020]Splendid_MineCraft

## 题目

- 来源：PCHAL-2026-0846（Easy）
- 题型：RE

## 信号

32位PE，strings含ACTF{与5mcsM<，三段strtok格式，核心是SMC自修改代码

## 突破口

公开解法按0x72/0x20异或解密SMC还原三段yOu0y*/knowo3/5mcsM<，包flag{}提交

## 弯路 / 陷阱

缺IDA与wine动调无法自解SMC，改走公开writeup结论；原前缀ACTF{需换成flag{

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
