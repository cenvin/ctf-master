# 20261116 PWN · shop

## 题目

- 来源：PCHAL-2026-3057（Easy）
- 题型：PWN

## 信号

缺思路兼时间到

## 突破口

菜单look/buy/sale，flag商品买价200而初始money100，疑重复sale同槽竞态刷钱

## 弯路 / 陷阱

试过pipeline连发sale槽0/1共4~6次再买flag并look，均未打印/flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
