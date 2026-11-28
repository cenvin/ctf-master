# 20261120 PWN · cmcc_simplerop

## 题目

- 来源：PCHAL-2026-3030（Easy）
- 题型：PWN

## 信号

PWN栈溢出ret2libc题,env=1需靶机

## 突破口

start报ERR 409槽位满active_count=1/limit=1

## 弯路 / 陷阱

平台仅1靶机槽已被占,无URL无法交互

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
