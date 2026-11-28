# 20261121 PWN · cmcc_simplerop

## 题目

- 来源：PCHAL-2026-3030（Easy）
- 题型：PWN

## 信号

静态链接32位无system/binsh,栈溢出偏移0x20

## 突破口

read写/bin/sh到bss,pop_edx_ecx_ebx+pop_eax=int80(11,...)execve getshell

## 弯路 / 陷阱

gadget地址用IDA不准需动态核对,writeup地址恰好通用

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
