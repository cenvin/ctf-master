# 20261123 WEB · [RoarCTF 2019]Easy Calc

## 题目

- 来源：PCHAL-2026-1297（Easy）
- 题型：WEB

## 信号

Easy Calc源码eval echo+黑名单拦空格引号$

## 突破口

%20num=绕过外部openresty WAF

## 弯路 / 陷阱

chr拼路径scandir(/)找/f1agg,file_get_contents读

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
