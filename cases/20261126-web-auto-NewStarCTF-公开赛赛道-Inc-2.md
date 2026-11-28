# 20261126 WEB · [NewStarCTF 公开赛赛道]IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

include(seed.php)固定种子mt_rand,Hint=1219893521,PHP8.3 mt_srand(1145146)首值正好匹配

## 突破口

库给seed1145146,本地PHP8算次值1202031004 POST guess过

## 弯路 / 陷阱

file需含NewStar且非base/..;用php://filter/read=string.rot13

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
