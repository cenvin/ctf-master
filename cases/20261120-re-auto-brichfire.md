# 20261120 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32 CrackMe带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile无CRT,Cracking Success串

## 突破口

库4次命中,strings与wine均试过失败

## 弯路 / 陷阱

无radare2/符号执行环境,反调试壳短时难破,缺工具跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
