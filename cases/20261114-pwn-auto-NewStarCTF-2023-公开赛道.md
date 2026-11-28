# 20261114 PWN · [NewStarCTF 2023 公开赛道]canary

## 题目

- 来源：PCHAL-2026-3411（Easy）
- 题型：PWN

## 信号

canary PWN需靶机,但environment limit=1仍被第10题占用,start必返409

## 突破口

缺时间:泄漏canary+多步交互无法在收尾前完成

## 弯路 / 陷阱

预算接近收尾线,优先保证wrap+pack必做项

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
