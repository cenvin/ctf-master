# 20261121 PWN · [NewStarCTF 公开赛赛道]ret2csu1

## 题目

- 来源：PCHAL-2026-3358（Easy）
- 题型：PWN

## 信号

源码带后门ohMyBackdoor+0x40=gift3直接syscall execve

## 突破口

read40字节溢出用csu gadget传rdi=/bin/cat,rsi=gift2{/bin/cat,/flag,NULL},rdx=0调gift3

## 弯路 / 陷阱

csu返回需rbx==rbp对齐,SSL靶机

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
