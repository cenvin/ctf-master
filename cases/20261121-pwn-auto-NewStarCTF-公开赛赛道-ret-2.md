# 20261121 PWN · [NewStarCTF 公开赛赛道]ret2csu1

## 题目

- 来源：PCHAL-2026-3358（Easy）
- 题型：PWN

## 信号

源码给出gift3=ohMyBackdoor+0x40是syscall execve,参数gift1=/bin/cat,gift2含/flag

## 突破口

ret2csu用csu_pop+csu_call调gift3ptr

## 弯路 / 陷阱

chain已发但execve未输出flag,可能rdi32位或gift3ptr存值判断有误

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
