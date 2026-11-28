# 20261123 WEB · [网鼎杯 2020 朱雀组]phpweb

## 题目

- 来源：PCHAL-2026-1486（Easy）
- 题型：WEB

## 信号

index.php的func参数有disable_fun黑名单

## 突破口

highlight_file读源码见Test类__destruct,unserialize未禁,构造序列化触发system读flag

## 弯路 / 陷阱

system直连被Hacker拦,反序列化绕过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
