# 20261114 MISC · Beautiful_Side

## 题目

- 来源：PCHAL-2026-0460（Easy）
- 题型：MISC

## 信号

zip内BeautifulSide.jpg;题面美丽的一半;foremost分离jpg尾部得半张二维码

## 突破口

半张二维码用QRazyBox补定位角与格式信息位后扫码得flag{OQWIC_4DS1A_S034S}

## 弯路 / 陷阱

只有半张需补格式字符串0-6位,光补定位角不够;qrazybox需手工填格子

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
