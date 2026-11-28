# 20261120 MISC · [*CTF2019]She

## 题目

- 来源：PCHAL-2026-0484（Easy）
- 题型：MISC

## 信号

RPG Maker游戏957文件,地图对话get 30 flags/cabinet under candlestick

## 突破口

库无命中需玩游戏收集30片段,Scripts.rxdata是ruby marshal

## 弯路 / 陷阱

无ruby无法解析脚本,缺游戏运行环境,缺工具超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
