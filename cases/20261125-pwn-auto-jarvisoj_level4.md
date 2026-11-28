# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

32位NoPIE栈溢出偏移140,ret2libc泄露write

## 突破口

靶机TCP连上无回显泄露收空

## 弯路 / 陷阱

缺靶机交互,pwntools不可用

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
