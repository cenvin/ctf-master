# 20261117 PWN · babyheap_0ctf_2017

## 题目

- 来源：PCHAL-2026-0066（Easy）
- 题型：PWN

## 信号

ELF64 PIE+stripped Ubuntu16 babyheap经典fastbin

## 突破口

已启动靶机拿到TCP地址

## 弯路 / 陷阱

缺工具/时间:库无现成exp,从零写fastbin dup+malloc_hook远程调试超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
