# 20261116 MISC · [SWPU2019]Android2

## 题目

- 来源：PCHAL-2026-0514（Easy）
- 题型：MISC

## 信号

APK 套娃,lib/fake.so 实为 WPS xls

## 突破口

res/app2.txt 是真 APK,so 字符串出 flag

## 弯路 / 陷阱

第一层库是干扰,flag 字面多一个 } 已尝试

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
