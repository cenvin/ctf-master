# 20261128 WEB · [NewStarCTF 公开赛赛道]BabySSTI_Three

## 题目

- 来源：PCHAL-2026-2934（Easy）
- 题型：WEB

## 信号

{{7*7}}=49 确认 SSTI；WAF 拦下划线 双引号 + ~ globals 等词

## 突破口

用 \xNN 全部转义属性名，经 lipsum globals builtins import os 读 /flag_in_h3r3_52daad

## 弯路 / 陷阱

把每个属性名逐字符转义可绕过关键字黑名单

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

WAF 比前几题更严，直接拦下划线、双引号与 globals 等词。把所有属性名逐字符转成 \xNN 后，原本的关键字黑名单完全失效；这说明拦的是字符串形状而不是运行时能力。
