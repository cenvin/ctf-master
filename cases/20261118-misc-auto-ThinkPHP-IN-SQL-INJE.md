# 20261118 MISC · [ThinkPHP]IN SQL INJECTION

## 题目

- 来源：PCHAL-2026-5427（Easy）
- 题型：MISC

## 信号

vulhub ThinkPHP5 in注入,库案例说updatexml回显可用

## 突破口

本靶机所有payload(报错/union/枚举)均返回固定Hello,admin,行为与预期不符

## 弯路 / 陷阱

缺有效回显通道,无法拿动态flag,不死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
