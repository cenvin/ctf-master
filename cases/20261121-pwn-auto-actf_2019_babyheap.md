# 20261121 PWN · actf_2019_babyheap

## 题目

- 来源：PCHAL-2026-1841（Easy）
- 题型：PWN

## 信号

ELF64 stripped堆题Ubuntu18,经典fastbin attack

## 突破口

需leak libc+double free打__malloc_hook+one_gadget,链长且one_gadget偏移随libc版本

## 弯路 / 陷阱

8分钟内未写完适配菜单的exp,缺现成脚本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
