# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

32位NoPIE栈溢出偏移140,write/read泄露libc base=0xf7e7d000

## 突破口

libcdb在线查询SSL失败,system/binsh多候选全core dump

## 弯路 / 陷阱

缺精确libc2.23偏移+交互式shell调不动,4分钟预算不够

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
