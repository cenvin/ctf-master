# 20261119 MISC · [DASCTF X CBCTF 2023｜无畏者先行]justlisten

## 题目

- 来源：PCHAL-2026-4526（Easy）
- 题型：MISC

## 信号

汉信码密码0urS3cret解密bmp得68字符表

## 突破口

wav每0.1s一个频率共10种映射0-9,每两位查表拼出DASCTF

## 弯路 / 陷阱

误把旧sstv图当flag,实际是频率统计非SSTV,库无同类从头推

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
