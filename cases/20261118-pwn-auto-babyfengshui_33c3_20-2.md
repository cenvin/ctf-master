# 20261118 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE+PartialRELRO,菜单add/del/display/update,UAF改desc指针

## 突破口

free@got=804b010,puts@got=804b024,需leak libc再改free@got为system

## 弯路 / 陷阱

靶机SSL:9999交互协议已探明,但完整堆布局exp调试超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
