# 20261124 PWN · picoctf_2018_got_shell

## 题目

- 来源：PCHAL-2026-1828（Easy）
- 题型：PWN

## 信号

程序允许任意地址写4字节mov[addr]=value然后exit

## 突破口

覆写exit@got=0x804a014为win=0x804854b函数其内system(/bin/sh)

## 弯路 / 陷阱

陷阱:换新靶机后必须查新URL,旧host连到上一题靶机输出乱码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
