# 20261118 PWN · bjdctf_2020_babyrop

## 题目

- 来源：PCHAL-2026-1965（Easy）
- 题型：PWN

## 信号

标准ret2libc,pop rdi=0x400733,溢出偏移40,有puts@got可leak

## 突破口

靶机SSL连接返回RANGE KEEPER TARGET NOT FOUND占位banner,无真实程序交互

## 弯路 / 陷阱

靶机环境不可用,非题目本身问题

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
