# 20261118 PWN · babyheap_0ctf_2017

## 题目

- 来源：PCHAL-2026-0066（Easy）
- 题型：PWN

## 信号

UAF堆重叠打malloc_hook:unsorted泄露libc,fastbin attack写one_gadget

## 突破口

联网取Wiki硬编码偏移exp,SSL remote一把梭cat /flag

## 弯路 / 陷阱

库里记录卡在此题,本次补完;one_gadget=libc+0x4526a

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
