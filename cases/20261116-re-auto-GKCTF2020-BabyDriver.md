# 20261116 RE · [GKCTF2020]BabyDriver

## 题目

- 来源：PCHAL-2026-4793（Easy）
- 题型：RE

## 信号

Win10 x64驱动.sys,题面注明flag{}内是32位小写,实为迷宫题

## 突破口

键盘过滤驱动用扫描码控制上下左右IKJL,路径LKKKLLKLKKKLLLKKKLLLLLL取md5,本地核验一致

## 弯路 / 陷阱

按扫描码而非ASCII读键;别直接把路径当flag,要md5的32位小写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
