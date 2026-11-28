# 20261116 PWN · jarvisoj_test_your_memory

## 题目

- 来源：PCHAL-2026-3015（Easy）
- 题型：PWN

## 信号

缺思路：靶机 flag 路径或输出回传，非缺工具

## 突破口

win_func@0x80485bd 加 cat flag@0x80487e0 加 offset23 三种布局只回 core dump

## 弯路 / 陷阱

试过 SSL 与普通 socket、参数放第一二槽、核对 .rodata VA 均未拿到 flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
