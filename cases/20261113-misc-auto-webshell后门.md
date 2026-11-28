# 20261113 MISC · webshell后门

## 题目

- 来源：PCHAL-2026-0458（Easy）
- 题型：MISC

## 信号

member/zp.php 是 webshell，注释里 angel=md5

## 突破口

md5 值即 flag

## 弯路 / 陷阱

先在 qq.api.php 加密后门上死磕，其实 zp.php 注释直接给了

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
