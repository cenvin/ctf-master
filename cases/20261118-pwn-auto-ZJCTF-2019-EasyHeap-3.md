# 20261118 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

edit的size用户可控可堆溢出,目标改magic(0x6020c0)>0x1305触发l33t的system(cat flag)

## 突破口

交互与靶机SSL均通,fastbin attack到bss需fake chunk size=0x7x但magic/completed/heaparray相邻区全0

## 弯路 / 陷阱

\x缺思路:需house-of-spirit/largebin写bss,PWN调试超4分钟预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
