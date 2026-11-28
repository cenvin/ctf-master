# 20261118 WEB · XSS1

## 题目

- 来源：PCHAL-2026-2636（Easy）
- 题型：WEB

## 信号

n1book XSS闯关5关:alert被劫持触发即跳关,playwright逐关注入

## 突破口

L1-3参数username,L4 jumpUrl/L5 form action卡住,直接访问level7

## 弯路 / 陷阱

flag在level7,去掉n1book{}前缀再包flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
