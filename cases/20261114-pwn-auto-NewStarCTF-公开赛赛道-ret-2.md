# 20261114 PWN · [NewStarCTF 公开赛赛道]ret2shellcode

## 题目

- 来源：PCHAL-2026-3349（Easy）
- 题型：PWN

## 信号

64位PIE但mmap固定0x233000(RWX),两次read:先写shellcode再read(rbp-0x30,0x100)溢出

## 突破口

偏移56+p64(0x233000),27字节execve(/bin//sh),SSL连靶机拿shell读/flag

## 弯路 / 陷阱

PIE不影响因mmap地址固定;read非scanf可含0x00;禁2>/dev/null

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
