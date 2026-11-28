# 20261129 WEB · [2022DASCTF X SU 三月春季挑战赛]ezpop

## 题目

- 来源：PCHAL-2026-2289（Easy）
- 题型：WEB

## 信号

首页给出完整 POP 链源码，POST cmd 反序列化

## 突破口

序列化 fin→what→fin→crow→fin→mix，m1 以换行开头跳出 eval('#')；flag 在 H0mvz850F.php 的 PHP 注释里，普通输出看不到，需 bin2hex

## 弯路 / 陷阱

flag 在注释时 file_get_contents 的回显会被前面的文字盖住，hex 输出最稳

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
