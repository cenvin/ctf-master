# 20261118 PWN · mrctf2020_shellcode

## 题目

- 来源：PCHAL-2026-2129（Easy）
- 题型：PWN

## 信号

64位栈可执行+RWX,main读0x400到rbp-0x410后call rax直接执行shellcode

## 突破口

shellcraft.amd64.linux.sh()拿shell,cat /flag得CTF2{}

## 弯路 / 陷阱

陷阱:SSL通道要send不加换行+recvall兜底

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
