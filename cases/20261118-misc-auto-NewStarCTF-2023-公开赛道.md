# 20261118 MISC · [NewStarCTF 2023 公开赛道]新建Python文件

## 题目

- 来源：PCHAL-2026-4536（Easy）
- 题型：MISC

## 信号

pyc反编译是斐波那契无害代码,docstring写carrier提示stegosaurus

## 突破口

无操作数指令(op<90)的操作数字节藏payload,按func对象逆序拼接

## 弯路 / 陷阱

库里剑龙条目同一手法;pip的stegosaurus是空包,手写xdis提取

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
