# 20261119 RE · [FlareOn5]FLEGGO

## 题目

- 来源：PCHAL-2026-0721（Easy）
- 题型：RE

## 信号

FlareOn5 FLEGGO:48个原生x86状态机exe链式,非.NET(dnfile返回None)

## 突破口

每exe用rand+时间种子决定跳转顺序,需patch时间或暴力遍历48状态

## 弯路 / 陷阱

本机无mono/反编译工具,静态分析48exe链超预算,缺工具缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
