# 20261119 RE · [DASCTF NOV X联合出题人2022年度积分榜争夺赛！]babytea

## 题目

- 来源：PCHAL-2026-4883（Easy）
- 题型：RE

## 信号

PE32 C++魔改TEA,有ASCII表,4处魔改:init异或a/b、sum溢出x0x1234567、末x0x89ABCDEF

## 突破口

逆向TEA解密逻辑

## 弯路 / 陷阱

库无命中,联网WP得flag串;格式DASCTF{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
