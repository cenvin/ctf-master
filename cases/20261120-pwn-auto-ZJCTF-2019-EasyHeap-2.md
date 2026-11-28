# 20261120 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

ZJCTF2019 EasyHeap经典堆题,edit越界改magic触发system

## 突破口

库8次卡fastbin伪造失败/house-of-force缺heap泄露

## 弯路 / 陷阱

靶机ready但URL=None无pwntools无法打远程,缺环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
