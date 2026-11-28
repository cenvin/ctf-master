# 20261113 WEB · afr_1

## 题目

- 来源：PCHAL-2026-5032（Easy）
- 题型：WEB

## 信号

302跳?p=hello

## 突破口

php://filter读源码:include $_GET[p].php,再读flag.php注释

## 弯路 / 陷阱

php://input没开,别死磕RCE

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
