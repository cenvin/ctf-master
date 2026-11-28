# 20261114 MISC · BUU CODE REVIEW 1

## 题目

- 来源：PCHAL-2026-5295（Easy）
- 题型：MISC

## 信号

PHP源码审计:md5数组绕过+引用反序列化

## 突破口

correct=&input使destruct恒真,R:2引用

## 弯路 / 陷阱

首次grep只搜flag{漏了CTF2前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
