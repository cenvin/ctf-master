# 20261119 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

edit的size可控越界写,改magic(0x6020c0)>0x1305触发l33t的system

## 突破口

库4条记录均失败:BSS全0致fastbin伪造chunk失效,house-of-force缺heap泄露

## 弯路 / 陷阱

fastbin改free@got为system走通但free未触发shell,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
