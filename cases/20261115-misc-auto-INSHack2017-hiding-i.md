# 20261115 MISC · [INSHack2017]hiding-in-plain-sight

## 题目

- 来源：PCHAL-2026-3912（Easy）
- 题型：MISC

## 信号

PNG的IHDR后有非标准inSa块16821B

## 突破口

提取出内嵌600x400 JPEG,红字INSA{l337...},改包flag{}

## 弯路 / 陷阱

run_stego与对比度增强全是噪声,别在像素层死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
