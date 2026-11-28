# 20261119 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

git泄露:完整.git仓库,当前flag.txt=别看我！

## 突破口

git stash show -p stash@{0}直接给出diff:+flag{Yesec#1s#c@ibi},秒解

## 弯路 / 陷阱

读库无命中,套路:git题先看stash/reflog/悬空commit

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
