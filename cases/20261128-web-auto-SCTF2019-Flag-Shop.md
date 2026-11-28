# 20261128 WEB · [SCTF2019]Flag Shop

## 题目

- 来源：PCHAL-2026-1235（Easy）
- 题型：WEB

## 信号

登录给 JWT，jkl=20，商品价 1e27，POST /shop 报 no enough jkl

## 突破口

未突破：1-4 位口令与常见 secret 均无法伪造 JWT，none 算法 500

## 弯路 / 陷阱

记账：不是工具缺口，是 secret 缺口；10 分钟规则下先 pass

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
