# 20261115 MISC · [NewStarCTF 2023 公开赛道]压缩包们

## 题目

- 来源：PCHAL-2026-4513（Easy）
- 题型：MISC

## 信号

时间到+缺思路

## 突破口

双层zip:外层local头BadMagic,内层flag.txt LOCAL_flag=0x0009伪加密

## 弯路 / 陷阱

zip_diag.py自身TypeError但吐出信号;修bit0后zipfile仍BadMagic,收尾优先

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
