# 20261115 RE · [SUCTF2019]hardcpp

## 题目

- 来源：PCHAL-2026-0680（Easy）
- 题型：RE

## 信号

Unity Mono,核心在Managed/Assembly-CSharp.dll

## 突破口

ButtonSpawnFruit:原料sha1=1001,md5大写取前20位

## 弯路 / 陷阱

陷阱:md5 ToString X2大写+Substring(0,20),别交全32位

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
