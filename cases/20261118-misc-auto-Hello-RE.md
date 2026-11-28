# 20261118 MISC · Hello, RE

## 题目

- 来源：PCHAL-2026-5051（Easy）
- 题型：MISC

## 信号

PE32+ MinGW,main里scanf读入后strcmp(rbp-40,VA404018)

## 突破口

objdump定位比较串n1book{Welcome_to_reversing_world!},题面要求包flag{}提交accepted

## 弯路 / 陷阱

陷阱:原串是n1book{}格式,平台要flag{}包裹

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
