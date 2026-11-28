# 20261116 MISC · PikaChu

## 题目

- 来源：PCHAL-2026-5300（Easy）
- 题型：MISC

## 信号

缺思路:flag真实存放位置

## 突破口

RCE(rce_eval system)打通,ENV里FLAG=not_flag是假值,/app仅源码

## 弯路 / 陷阱

试过LFI读/flag、全盘find、proc1environ、弱口令、61页扫描均未命中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
