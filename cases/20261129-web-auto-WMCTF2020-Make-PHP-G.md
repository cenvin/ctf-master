# 20261129 WEB · [WMCTF2020]Make PHP Great Again

## 题目

- 来源：PCHAL-2026-2267（Easy）
- 题型：WEB

## 信号

源码只有 require_once('flag.php') 与 require_once($_GET['file'])

## 突破口

php://filter 可读 /etc/passwd，但已 include 的 PHP 文件被 once 机制跳过，10 分钟规则跳过

## 弯路 / 陷阱

记账：require_once 去重是核心障碍，下次从改变 once 标识入手

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
