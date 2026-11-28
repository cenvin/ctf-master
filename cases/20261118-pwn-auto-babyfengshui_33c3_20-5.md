# 20261118 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆题babyfengshui,UAF改desc指针,free@got=804b010/puts@got=804b024需leak libc再改free@got=system

## 突破口

库已探明SSL9999交互与GOT地址

## 弯路 / 陷阱

缺时间:完整32位堆风水exp从头写+调靶机超8分钟预算,库已多次卡此

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
