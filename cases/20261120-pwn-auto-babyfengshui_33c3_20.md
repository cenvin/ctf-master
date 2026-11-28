# 20261120 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆风水UAF,库4次命中:free@got=804b010,puts@got=804b024,需leak libc改free@got=system

## 突破口

库已探明靶机SSL9999但完整堆布局exp未沉淀

## 弯路 / 陷阱

剩余5分钟不够写+调堆利用EXP,缺时间跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
