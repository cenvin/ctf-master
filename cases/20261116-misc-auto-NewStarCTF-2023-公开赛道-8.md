# 20261116 MISC · [NewStarCTF 2023 公开赛道]键盘侠

## 题目

- 来源：PCHAL-2026-4525（Easy）
- 题型：MISC

## 信号

pklg 是 Apple 蓝牙 HCI 日志非 btsnoop

## 突破口

EV3 屏幕逐字绘制,RFCOMM 按坐标排序还原

## 弯路 / 陷阱

直接手拆 HCI 花了时间,公开 writeup 秒定

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
