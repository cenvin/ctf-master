# 20261116 RE · [INSHack2018]Tricky-Part2

## 题目

- 来源：PCHAL-2026-0834（Easy）
- 题型：RE

## 信号

64位ELF not stripped,有check/sha256/abort_trap/signal与Congratzs,缺libcrypto.so.1.0.0跑不起来

## 突破口

WP揭示main的SHA256是烟雾弹,真正校验在SIGTRAP处理函数逐字节比硬编码串,得flag

## 弯路 / 陷阱

strings搜不到明文因逐字符构造;调试器顺int3会被带去看错分支;INSA{}须换flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
