# 20261120 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

33C3 babyfengshui经典堆UAF+overlap,需fastbin攻击malloc_hook

## 突破口

无pwntools+缺libc2.23,纯socket交互利用链长

## 弯路 / 陷阱

连续PWN超4分钟铁律,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
