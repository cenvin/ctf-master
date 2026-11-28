# 20261119 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32控制台CrackMe带反调试壳(检MZ/PE头)大量SVW/WWWWW花指令

## 突破口

无CRT仅ReadFile/WriteFile,strings无明文校验串

## 弯路 / 陷阱

wine缺kernel32.dll跑不起来,dnfile非.NET,静态脱壳花指令超预算,缺工具缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
