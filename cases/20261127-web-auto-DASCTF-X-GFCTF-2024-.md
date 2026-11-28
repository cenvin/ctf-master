# 20261127 WEB · [DASCTF X GFCTF 2024｜四月开启第一局]cool_index

## 题目

- 来源：PCHAL-2026-2988（Easy）
- 题型：WEB

## 信号

JWT+index类型混淆可拿articles[7]flag,但env=1需靶机

## 突破口

start ERR409槽位满active1/limit1

## 弯路 / 陷阱

缺环境跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
