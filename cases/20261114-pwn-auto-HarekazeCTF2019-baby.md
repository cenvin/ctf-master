# 20261114 PWN · [HarekazeCTF2019]baby_rop

## 题目

- 来源：PCHAL-2026-0239（Easy）
- 题型：PWN

## 信号

64位NoPIE，main里scanf(%s)写[rbp-0x10]溢出，偏移24；自带system@plt与/bin/sh字符串

## 突破口

ROP链A*24+pop_rdi(0x400683)+binsh(0x601048)+system(0x400490)拿shell，flag在/home/babyrop/flag

## 弯路 / 陷阱

flag不在/flag须find；靶机偶发SSL EOF要重试；submit曾回502需重发

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
