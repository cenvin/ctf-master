# 20261127 PWN · ciscn_2019_ne_5

## 题目

- 来源：PCHAL-2026-0212（Easy）
- 题型：PWN

## 信号

密码administrator,选1写log,选4触发GetFlag的strcpy溢出

## 突破口

WP命中:偏移0x48+4=76,payload=a*76+system0x80484d0+aaaa+sh0x80482ea,SSL靶机

## 弯路 / 陷阱

flag本身是CTF2{}格式非flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
