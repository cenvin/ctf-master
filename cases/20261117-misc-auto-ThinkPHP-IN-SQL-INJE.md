# 20261117 MISC · [ThinkPHP]IN SQL INJECTION

## 题目

- 来源：PCHAL-2026-5427（Easy）
- 题型：MISC

## 信号

ThinkPHP5 ids[]参数名报错注入成功拿到user()/database=cat

## 突破口

updatexml回显可用但MySQL5.5 information_schema查询返回空

## 弯路 / 陷阱

猜表未中且时间耗尽,缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
