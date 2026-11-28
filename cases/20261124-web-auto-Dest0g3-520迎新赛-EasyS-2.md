# 20261124 WEB · [Dest0g3 520迎新赛]EasySSTI

## 题目

- 来源：PCHAL-2026-2855（Easy）
- 题型：WEB

## 信号

username={{7*7}}回显49确认SSTI

## 突破口

黑list含_/空格/引号/class/globals/builtins/read,用{%set换行}下划线由(()

## 弯路 / 陷阱

select

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
