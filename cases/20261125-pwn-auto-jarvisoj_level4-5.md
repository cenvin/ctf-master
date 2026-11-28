# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

32位NoPIE栈溢出偏移140,仅read/write无system

## 突破口

需ret2libc泄露base起交互shell

## 弯路 / 陷阱

历史libc版本未匹配+shell调不动,4分钟不够

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
