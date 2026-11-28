# 20261114 PWN · jarvisoj_level2_x64

## 题目

- 来源：PCHAL-2026-1737（Easy）
- 题型：PWN

## 信号

64位NoPIE，vulnerable_function的buf=[rbp-0x80]却read 0x200，溢出偏移136

## 突破口

ROP链pop_rdi;ret(0x4006b3)+binsh(0x600a90)+system_plt(0x4004c0)读/flag

## 弯路 / 陷阱

start须带old删旧靶机避免409；本次system无需额外ret对齐

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
