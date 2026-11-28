# 20261118 PWN · hitcontraining_uaf

## 题目

- 来源：PCHAL-2026-1577（Easy）
- 题型：PWN

## 信号

32位非PIE有magic函数,标准HackNote UAF可秒

## 突破口

靶机环境错配:连上后菜单是Baby Heap in 2017(babyheap题)非HackNote

## 弯路 / 陷阱

缺环境:shell命令无法对应,abort

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
