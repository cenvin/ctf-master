# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

32位ELF栈溢出padding=140,write/read@plt无system需ret2libc

## 突破口

leak到write@got,试4个libc候选system地址shell起来即断(libc版本未精确匹配)

## 弯路 / 陷阱

缺时间:Ubuntu16 libc2.23精确偏移未定+交互式shell调试超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
