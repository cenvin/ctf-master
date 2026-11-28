# 20261120 MISC · [RCTF2019]printer

## 题目

- 来源：PCHAL-2026-0488（Easy）
- 题型：MISC

## 信号

USB打印机TSPL流量,库只渲染BAR漏BITMAP

## 突破口

提取BAR画块+2张BITMAP位图拼接,独立渲染bitmap得hC3pNIkdK

## 弯路 / 陷阱

提交gid别用practice ground用题目gid,后段转小写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
