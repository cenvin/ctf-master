# 20261117 MISC · [NewStarCTF 公开赛赛道]奇怪的PDF

## 题目

- 来源：PCHAL-2026-4467（Easy）
- 题型：MISC

## 信号

PDF header被改成0000-1.7

## 突破口

补%PDF头后用WBstego无密码解密出flag

## 弯路 / 陷阱

pdfimages/文本层/binwalk都是弯路,flag藏在wbstego流

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
