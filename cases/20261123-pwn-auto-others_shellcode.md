# 20261123 PWN · others_shellcode

## 题目

- 来源：PCHAL-2026-1748（Easy）
- 题型：PWN

## 信号

32位PIE但栈可执行,main直接call getShell

## 突破口

getShell内execve(/bin/sh),运行即给shell,SSL连靶机cat /flag

## 弯路 / 陷阱

nc_ssl=true需Python ssl socket,无banner别等

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
