# 20261116 PWN · jarvisoj_fm

## 题目

- 来源：PCHAL-2026-1572（Easy）
- 题型：PWN

## 信号

32位NoPIE,read后printf(buf)格式化串,x@0x0804a02c且x==4触发system('/bin/sh'),靶机TCP+nc_ssl

## 突破口

%p探测偏移=11,p32(x_addr)+%11,cat flag得CTF2{...}

## 弯路 / 陷阱

靶机须ssl.wrap_socket,pwntools未装用原生socket;动态flag是CTF2{}原样提交

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
