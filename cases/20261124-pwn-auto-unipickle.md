# 20261124 PWN · unipickle

## 题目

- 来源：PCHAL-2026-914282（Easy）
- 题型：PWN

## 信号

pickle.loads用户输入无过滤

## 突破口

GitHub官方solution的X前缀UNICODE恶意loads执行os.system(/bin/sh)

## 弯路 / 陷阱

陷阱:flag在/app/flag.txt非/flag;换靶机需查新URL旧host连错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
