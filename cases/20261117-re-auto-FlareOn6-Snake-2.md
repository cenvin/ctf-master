# 20261117 RE · [FlareOn6]Snake

## 题目

- 来源：PCHAL-2026-0744（Easy）
- 题型：RE

## 信号

FlareOn6 Snake NES贪吃蛇,WP交叉验证:NARPAS-SWORD@FLARE-ON.COM

## 突破口

蛇长0x33进关,patch内存0x25=0x33/0x26=0xf0或跳C844显示flag

## 弯路 / 陷阱

陷阱:题面要求flag{}包裹大写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
