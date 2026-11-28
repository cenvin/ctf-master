# 20261128 WEB · [NewStarCTF 公开赛赛道]HTTP

## 题目

- 来源：PCHAL-2026-2935（Easy）
- 题型：WEB

## 信号

GET name=flag 在注释里给出 key；POST key 后提示不是 admin

## 突破口

Cookie user=admin + GET name=flag + POST key=ctfisgood 直接得到 flag

## 弯路 / 陷阱

分段提示要按 GET→POST→Cookie 顺序读，别只换一个参数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
