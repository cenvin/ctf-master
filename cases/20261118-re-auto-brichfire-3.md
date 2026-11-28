# 20261118 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32控制台带反调试壳(检MZ/PE头/节数),仅ReadFile/WriteFile,有Cracking Success串

## 突破口

strings与wine均试过

## 弯路 / 陷阱

缺工具:wine缺kernel32.dll跑不起来,带壳静态逆向超4分钟预算,库已两次记此卡点

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
