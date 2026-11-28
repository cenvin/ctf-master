# 20261115 RE · firmware

## 题目

- 来源：PCHAL-2026-0625（Easy）
- 题型：RE

## 信号

TP-Link固件,定位到0x120000 squashfs v4

## 突破口

缺unsquashfs/7z不认/python库被PEP668挡,未解出后门IP

## 弯路 / 陷阱

缺工具,下次装unsquashfs或用binwalk -e

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
