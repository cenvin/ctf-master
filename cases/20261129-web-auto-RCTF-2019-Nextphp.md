# 20261129 WEB · [RCTF 2019]Nextphp

## 题目

- 来源：PCHAL-2026-2307（Easy）
- 题型：WEB

## 信号

index.php 直接 eval($_GET['a'])，但 open_basedir=/var/www/html 且 disable_functions 包含 system/curl 写入类

## 突破口

FLAG 环境变量是 not_flag，Web 目录只有 index.php/preload.php；10 分钟规则跳过

## 弯路 / 陷阱

记账：eval 到手不等于 getshell，open_basedir 是下一道门

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
