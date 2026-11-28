# 20261117 PWN · inndy_rop

## 题目

- 来源：PCHAL-2026-1745（Easy）
- 题型：PWN

## 信号

gets溢出32位静态ELF

## 突破口

read写/bin/sh到bss再execve的int80链

## 弯路 / 陷阱

陷阱:int80后hlt,须用0x806f430的int80ret;段基址off+0x8048000

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
