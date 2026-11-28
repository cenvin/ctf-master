# 20261119 WEB · [NewStarCTF 2023 公开赛道]Begin of PHP

## 题目

- 来源：PCHAL-2026-2927（Easy）
- 题型：WEB

## 信号

highlight_file泄露5层PHP源码

## 突破口

L1 md5弱比较0e+L2数组md5===sha1+L3 strcmp数组+L4 2024a+L5 extract注入flag5

## 弯路 / 陷阱

库旧409结论过期,靶机可用

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
