# 20261113 MISC · [BSidesSF2019]zippy

## 题目

- 来源：PCHAL-2026-0560（Easy）
- 题型：MISC

## 信号

pcapng中nc传输flag.zip,明文可见unzip命令带密码

## 突破口

follow tcp raw重组流,PK头起 carved,密码supercomplexpassword

## 弯路 / 陷阱

flag原文是CTF{}要换flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
