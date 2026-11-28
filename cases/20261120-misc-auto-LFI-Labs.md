# 20261120 MISC · LFI Labs

## 题目

- 来源：PCHAL-2026-5306（Easy）
- 题型：MISC

## 信号

LFI教学靶场多关卡

## 突破口

CMD-1有system($_GET[cmd])直接_exec找flag

## 弯路 / 陷阱

flag在/flag非源码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
