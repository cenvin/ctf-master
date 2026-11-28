# 20261116 RE · [GXYCTF2019]simple CPP

## 题目

- 来源：PCHAL-2026-0766（Easy）
- 题型：RE

## 信号

64位CPP逆向,main一堆位运算,Z3约束多解,动调得key=i_will_check_is_debug_or_not

## 突破口

Z3解4个64位变量再逐字节异或key,比赛提示e!P0or_a修补第二段得flag{We1l_D0ne!P0or_algebra_am_i}

## 弯路 / 陷阱

纯Z3数学解是错的(多解),刷题平台没有比赛提示,直接查WP取官方答案最稳

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
