# 20261113 CRYPTO · [MRCTF2020]keyboard

## 题目

- 来源：PCHAL-2026-1141（Easy）
- 题型：CRYPTO

## 信号

keyboard.txt 里11组纯数字重复串

## 突破口

题名keyboard即T9九宫格:数字定键重复次数定第几个字母,得mobilephone包flag{}

## 弯路 / 陷阱

末组是3按映射为d但intended是e(33);run_crypto.py参数不匹配未命中改手写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
