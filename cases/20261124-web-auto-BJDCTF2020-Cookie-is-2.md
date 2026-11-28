# 20261124 WEB · [BJDCTF2020]Cookie is so stable

## 题目

- 来源：PCHAL-2026-1366（Easy）
- 题型：WEB

## 信号

flag.php的username POST后写入user cookie,Twig渲染({{7*7}}回显49)

## 突破口

POST Twig payload registerUndefinedFilterCallback(exec)+getFilter(cat /flag)拿flag

## 弯路 / 陷阱

陷阱:payload必须用单引号,双引号被PHP实体化失效;需带submit字段才设user cookie

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
