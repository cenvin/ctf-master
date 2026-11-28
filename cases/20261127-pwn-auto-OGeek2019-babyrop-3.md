# 20261127 PWN · [OGeek2019]babyrop

## 题目

- 来源：PCHAL-2026-0232（Easy）
- 题型：PWN

## 信号

check函数strncmp长度取strlen(输入),首字节\0必过且buf2[7]=0xff使vuln的read长度movsx成-1溢出

## 突破口

ret2libc:write泄露libc基址再system(/bin/sh)拿flag

## 弯路 / 陷阱

libc-2.23偏移write=d43c0

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
