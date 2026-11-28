# 20261119 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

ZJCTF2019 EasyHeap经典堆题Ubuntu16,elf未去符号

## 突破口

库4条全失败:fastbin伪造失效/house-of-force缺heap泄露,需HouseOfSpirit+libc泄露

## 弯路 / 陷阱

本机无pwntools,16分钟内从头调试堆布局打远程EXP超预算,缺工具缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
