# 20261129 WEB · [NewStarCTF 公开赛赛道]又一个SQL

## 题目

- 来源：PCHAL-2026-2301（Easy）
- 题型：WEB

## 信号

首页提示 NewCTFer，comments.php name 参数

## 突破口

引号后的 SQL 片段一律被 WAF 拦，10 分钟规则跳过

## 弯路 / 陷阱

记账：一代直接 or 1=1，二代 error-based，这题是第三种过滤

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
