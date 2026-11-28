# 20261118 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需leak后改free@got为system

## 突破口

技能库已探明靶机SSL9999交互但完整堆布局exp

## 弯路 / 陷阱

缺思路:PWN堆利用从头写exp调试超预算,本轮17分钟不足

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
