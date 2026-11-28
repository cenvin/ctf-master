# 20261114 RE · [UTCTF2020]basic-re

## 题目

- 来源：PCHAL-2026-0879（Easy）
- 题型：RE

## 信号

not stripped 的 x86-64 ELF

## 突破口

strings 直接命中 utflag{str1ngs_1s_y0ur_fr13nd},无需反汇编

## 弯路 / 陷阱

去掉 utflag 前缀换 flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
