# 20261120 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

ZJCTF经典堆题,create任意size+edit溢出+delete置零无doublefree

## 突破口

需house-of-spirit/fastbin打malloc_hook+libc泄漏,但无show功能

## 弯路 / 陷阱

缺本地libc2.23+pwntools未就绪,利用链超4分钟铁律

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
