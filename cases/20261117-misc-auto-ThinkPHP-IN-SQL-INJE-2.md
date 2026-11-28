# 20261117 MISC · [ThinkPHP]IN SQL INJECTION

## 题目

- 来源：PCHAL-2026-5427（Easy）
- 题型：MISC

## 信号

vulhub ThinkPHP in注入需靶机

## 突破口

start报409环境数限制active_count=1/limit=1,DELETE旧环境返回NOT_FOUND,无环境列表API

## 弯路 / 陷阱

缺靶机URL无法读动态flag,非工具非思路是平台资源限制

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
