# 20261120 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32 CrackMe带SEH反调试壳,Cracking Success/Failed,有加密数据表

## 突破口

库5次卡需逆向数据表校验逻辑

## 弯路 / 陷阱

wine缺kernel32跑不起来,dis有SEH反调试,缺思路缺工具超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
