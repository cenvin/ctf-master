# 20261116 PWN · [NewStarCTF 2023 公开赛道]ret2libc

## 题目

- 来源：PCHAL-2026-3413（Easy）
- 题型：PWN

## 信号

缺思路：ret2libc全链路就绪，仅system落地一步未成

## 突破口

puts(binsh)已打印/bin/sh证明溢出偏移与base全对，但system始终不弹shell

## 弯路 / 陷阱

试过下载libc定偏移、libc.rip、DynELF报NoneType、多组ret对齐，单题已超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
