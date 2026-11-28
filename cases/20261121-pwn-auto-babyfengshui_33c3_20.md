# 20261121 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

edit无长度限制溢出改user1.desc,leak free@got得libc base对齐

## 突破口

已算出free=0xf7e7f750/base=0xf7e10000/system=0xf7e4ada0,写system到free_got后delete触发dumped core

## 弯路 / 陷阱

缺正确libc偏移或system调用参数,getshell最后一步未成

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
