# 20261127 MISC · [struts2]s2-001

## 题目

- 来源：PCHAL-2026-5429（Easy）
- 题型：MISC

## 信号

S2-001 OGNL注入,login.action的username参数,%{1+1}回显2确认RCE,可执行任意命令

## 突破口

已getshell但全盘find/grep/env均无flag文件,目标可能未挂载flag

## 弯路 / 陷阱

缺flag位置:非技术卡点

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
