# 20261122 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆风水edit溢出改desc指针

## 突破口

库历史已算出leak free@got+写system但getshell参数未成,本轮同步交互已修正仍差堆布局exp

## 弯路 / 陷阱

缺现成exp,4分钟铁律超时放弃

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
