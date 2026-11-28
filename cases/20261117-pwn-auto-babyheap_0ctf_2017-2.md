# 20261117 PWN · babyheap_0ctf_2017

## 题目

- 来源：PCHAL-2026-0066（Easy）
- 题型：PWN

## 信号

缺工具+缺思路:one_gadget未装,libc版本未定

## 突破口

卡在UAF fastbin打malloc_hook长链,4分钟手写exp不可控

## 弯路 / 陷阱

已确认fill溢出+free后dump有UAF,库case同结论

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
