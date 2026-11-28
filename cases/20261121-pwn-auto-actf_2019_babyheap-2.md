# 20261121 PWN · actf_2019_babyheap

## 题目

- 来源：PCHAL-2026-1841（Easy）
- 题型：PWN

## 信号

信号:actf_2019_babyheap,UAF,程序自带system和/bin/sh

## 突破口

突破口:add三个0x80,delete(0)delete(1),add(0x10,p64(binsh)+p64(system)),show(0)执行system(/bin/sh)

## 弯路 / 陷阱

陷阱:靶机nc_ssl需ssl=True;tcache LIFO删除顺序要[0,1]

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
