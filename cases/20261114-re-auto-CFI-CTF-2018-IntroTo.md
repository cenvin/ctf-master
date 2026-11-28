# 20261114 RE · [CFI-CTF 2018]IntroToPE

## 题目

- 来源：PCHAL-2026-0851（Easy）
- 题型：RE

## 信号

.NET GUI exe,改看UTF16字符串(strings -el)

## 突破口

资源里 base64 Q0ZJey5OZXRDI18xc19AdzNzMG0zfQ== 直接解码

## 弯路 / 陷阱

CFI{} 外壳换成 flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
