# 20261118 WEB · [GYCTF2020]Blacklist

## 题目

- 来源：PCHAL-2026-1401（Easy）
- 题型：WEB

## 信号

GYCTF2020 Blacklist,参数inject,select被过滤

## 突破口

读库命中堆叠注入:show databases得ctftraining,show tables得FlagHere,show columns得flag列

## 弯路 / 陷阱

handler `FlagHere` open+read first直接读flag,绕过select过滤

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
