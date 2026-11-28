# 20261114 MISC · [UTCTF2020]File Carving

## 题目

- 来源：PCHAL-2026-3963（Easy）
- 题型：MISC

## 信号

PNG 320x155 的IEND后偏移127759有PK魔数，追加2763字节ZIP

## 突破口

切出ZIP得未strip ELF，chmod运行打印utflag{2fbe9adc2ad89c71da48cabe90a121c0}

## 弯路 / 陷阱

别只扫LSB，File Carving重点看IEND后追加数据

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
