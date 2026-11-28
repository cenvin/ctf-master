# 20261118 WEB · [安洵杯 2019]easy_serialize_php

## 题目

- 来源：PCHAL-2026-1328（Easy）
- 题型：WEB

## 信号

反序列化字符串逃逸:serialize()后filter删flag/php变短

## 突破口

POST覆盖SESSION,6个flag逃逸img值指向d0g3_f1ag.php,提示真flag在/d0g3_fllllllag

## 弯路 / 陷阱

库里第一条命中直接给逃逸思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
