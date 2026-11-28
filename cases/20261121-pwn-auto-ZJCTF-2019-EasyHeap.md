# 20261121 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

edit无长度限制堆溢出,菜单4869后门需magic>0x1305

## 突破口

fastbin伪造chunk改heaparray[0]为free_got写system,delete /bin/sh getshell读/flag

## 弯路 / 陷阱

后门路径/home/pwn/flag不存在,read_input只读1次残留\n致Invalid Choice

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
