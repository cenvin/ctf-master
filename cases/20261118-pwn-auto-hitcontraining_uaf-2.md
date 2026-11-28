# 20261118 PWN · hitcontraining_uaf

## 题目

- 来源：PCHAL-2026-1577（Easy）
- 题型：PWN

## 信号

32位非PIE有magic调system(/bin/sh)

## 突破口

double free后add(8,p32(magic))覆盖func_ptr,print(0)触发拿shell

## 弯路 / 陷阱

陷阱:trigger index要试0/1/2,delete会free(content)崩溃应用print

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
