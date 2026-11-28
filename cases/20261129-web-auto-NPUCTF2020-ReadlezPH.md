# 20261129 WEB · [NPUCTF2020]ReadlezPHP

## 题目

- 来源：PCHAL-2026-2266（Easy）
- 题型：WEB

## 信号

首页 time.php?source 给出反序列化 gadget：__destruct 调 $b($a)

## 突破口

序列化 b=assert 得代码执行；原题 flag 文件是诱饵，动态 flag 在 getenv('FLAG')

## 弯路 / 陷阱

assert 在 PHP7 能执行字符串代码；不要只交原题 flag，先看环境变量

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
