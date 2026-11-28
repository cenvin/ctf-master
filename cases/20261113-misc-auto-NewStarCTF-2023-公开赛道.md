# 20261113 MISC · [NewStarCTF 2023 公开赛道]流量！鲨鱼！

## 题目

- 来源：PCHAL-2026-4512（Easy）
- 题型：MISC

## 信号

1.php?cmd=base64 /.ffff...GGGGGG 的gzip响应

## 突破口

双层base64解码得flag

## 弯路 / 陷阱

直接strings搜flag没中，需追HTTP流

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
