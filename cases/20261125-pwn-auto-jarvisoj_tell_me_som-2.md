# 20261125 PWN · jarvisoj_tell_me_something

## 题目

- 来源：PCHAL-2026-1612（Easy）
- 题型：PWN

## 信号

main栈溢出read0x100覆盖返回偏移136,good_game@0x400620读flag.txt

## 突破口

库只试ret2csu写GOT,直接ret2win跳good_game一次出

## 弯路 / 陷阱

flag前缀是CTF2{}不是flag{},提交格式陷阱

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
