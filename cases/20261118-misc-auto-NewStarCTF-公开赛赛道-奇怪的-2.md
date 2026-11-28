# 20261118 MISC · [NewStarCTF 公开赛赛道]奇怪的二维码

## 题目

- 来源：PCHAL-2026-4454（Easy）
- 题型：MISC

## 信号

code.png是Aztec码且中心bullseye定位符被抠,末尾附加帝国时代阿兹特克文明图

## 突破口

联网确认是Aztec_from_Age_of_Empires,submit验证accepted=True

## 弯路 / 陷阱

陷阱:gid是练习场ID非cid;手工重建bullseye未成但writeup确认flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
