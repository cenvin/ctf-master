# 20261116 PWN · jarvisoj_level3

## 题目

- 来源：PCHAL-2026-1761（Easy）
- 题型：PWN

## 信号

32位ret2libc,buf偏移140

## 突破口

libc.rip候选都崩,改DynELF动态解析system

## 弯路 / 陷阱

关键陷阱:DynELF多次leak污染栈,改用两阶段算delta=system-write恒定偏移,新连接leak write+delta

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
