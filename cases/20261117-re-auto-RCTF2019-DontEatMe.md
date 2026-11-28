# 20261117 RE · [RCTF2019]DontEatMe

## 题目

- 来源：PCHAL-2026-0654（Easy）
- 题型：RE

## 信号

RE32位控制台,RCTF{ wish变换 },srand(17)+fishFISH/DontEatM做TEA类校验

## 突破口

wine需WINEARCH=win32新prefix才能跑(wine修复法)

## 弯路 / 陷阱

10种wish均Oh no,逆向解密超时,缺思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
