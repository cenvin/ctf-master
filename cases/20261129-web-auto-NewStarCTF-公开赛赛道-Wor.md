# 20261129 WEB · [NewStarCTF 公开赛赛道]Word-For-You

## 题目

- 来源：PCHAL-2026-2293（Easy）
- 题型：WEB

## 信号

comments.php name 参数经典 SQL 注入

## 突破口

1' or 1=1# 一次 dump 所有留言，f1ag_is_here 的留言里就是 flag

## 弯路 / 陷阱

二代题用 error-based + substr 分段，别把两代的解法混用

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
