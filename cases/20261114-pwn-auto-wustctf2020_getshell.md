# 20261114 PWN · wustctf2020_getshell

## 题目

- 来源：PCHAL-2026-2138（Easy）
- 题型：PWN

## 信号

32位NoPIE，vulnerable里read溢出，符号有后门shell@0x804851b

## 突破口

遍历偏移，off=28时A*28+p32(shell)触发system(/bin/sh)读/flag

## 弯路 / 陷阱

start须带old删旧靶机；32位偏移是buf大小+4，别套x64的+8

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
