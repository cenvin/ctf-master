# 20261123 WEB · [MRCTF2020]Ezpop

## 题目

- 来源：PCHAL-2026-1440（Easy）
- 题型：WEB

## 信号

MRCTF Ezpop POP链Show->Test->Modifier->include

## 突破口

Show.source引用自身r:1触发__toString,php://filter读flag.php

## 弯路 / 陷阱

wp确切payload一把过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
