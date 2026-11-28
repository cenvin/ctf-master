# 20261119 WEB · [NewStarCTF 公开赛赛道]So Baby RCE

## 题目

- 来源：PCHAL-2026-2892（Easy）
- 题型：WEB

## 信号

cmd参数system命令执行,过滤cat/fl/空格/斜杠/星号等

## 突破口

PATH变量展开绕过斜杠未成功,cwd仅index.php

## 弯路 / 陷阱

缺细节调试时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
