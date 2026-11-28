# 20261119 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆风水UAF,add/del/display/update,改desc指针

## 突破口

库已探明free@got=804b010/puts@got=804b024,需leak libc再改free@got=system,但6条历史全卡完整EXP

## 弯路 / 陷阱

缺时间:32位堆利用链从头写+SSL9999调试超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
