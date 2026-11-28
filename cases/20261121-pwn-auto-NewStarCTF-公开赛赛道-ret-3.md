# 20261121 PWN · [NewStarCTF 公开赛赛道]ret2libc

## 题目

- 来源：PCHAL-2026-3348（Easy）
- 题型：PWN

## 信号

fgets(buf32,0x60)栈溢出40字节到ret

## 突破口

pop rdi leak puts@got算libc2.31 base再system(/bin/sh)

## 弯路 / 陷阱

附件带libc/ld偏移精确,SSL靶机需纯socket包装

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
