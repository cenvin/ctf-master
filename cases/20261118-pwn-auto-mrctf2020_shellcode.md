# 20261118 PWN · mrctf2020_shellcode

## 题目

- 来源：PCHAL-2026-2129（Easy）
- 题型：PWN

## 信号

PWN shellcode题,call *rax执行输入,靶机SSL TCP

## 突破口

发execve shellcode但shell无回显,dump core

## 弯路 / 陷阱

缺工具:无pwntools,SSL交互shellcode未通

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
