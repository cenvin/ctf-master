# 20261123 WEB · [NewStarCTF 公开赛赛道]我真的会谢

## 题目

- 来源：PCHAL-2026-2881（Easy）
- 题型：WEB

## 信号

我真的会谢三部分flag

## 突破口

.index.php.swp(vim交换文件)含PartTwo,www.zip的secret含PartThree,robots.txt/wp给PartOne

## 弯路 / 陷阱

vim -r恢复或直接strings读swp

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
