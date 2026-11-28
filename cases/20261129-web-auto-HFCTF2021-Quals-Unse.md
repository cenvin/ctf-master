# 20261129 WEB · [HFCTF2021 Quals]Unsetme

## 题目

- 来源：PCHAL-2026-2263（Easy）
- 题型：WEB

## 信号

index.php 给源码：$a=$_GET['a']; unset($f3->$a) 触发 F3 的 __unset

## 突破口

未找到可控的 eval 入口，10 分钟规则跳过

## 弯路 / 陷阱

记账：框架层 gadget 需要通读 base.php，不在线盲试

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
