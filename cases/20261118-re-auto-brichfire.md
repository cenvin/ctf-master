# 20261118 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32控制台,仅WriteFile/ReadFile无CRT,带反调试壳(检MZ/PE头/节数)

## 突破口

wine缺kernel32跑不起来,dnfile非.NET

## 弯路 / 陷阱

缺可运行wine环境,静态分析壳超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
