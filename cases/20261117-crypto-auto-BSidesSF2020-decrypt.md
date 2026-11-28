# 20261117 CRYPTO · [BSidesSF2020]decrypto-3

## 题目

- 来源：PCHAL-2026-1107（Easy）
- 题型：CRYPTO

## 信号

ELF崩溃留core

## 突破口

key残留在core堆扫描滑动窗口AES试解

## 弯路 / 陷阱

先被宽松printable坑了一次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
