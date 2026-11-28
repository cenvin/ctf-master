# 20261118 PWN · babyheap_0ctf_2017

## 题目

- 来源：PCHAL-2026-0066（Easy）
- 题型：PWN

## 信号

缺工具+版本未定:one_gadget未装,libc版本未定

## 突破口

卡在free后dump读到空,无法泄漏heap/libc,fastbin打malloc_hook链长

## 弯路 / 陷阱

试过SSL交互+修正Content格式+查库3份case均同结论

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
