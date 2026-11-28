# 20261122 RE · [NewStarCTF 公开赛赛道]前可见古人，后得见来者

## 题目

- 来源：PCHAL-2026-4859（Easy）
- 题型：RE

## 信号

MSVC exe无壳,main在0x411c40,输入经0x4118c0凯撒key=3(0x41a000)后与0x41a004的30字节目标逐字节比

## 突破口

逻辑验证transform(N[ISVJMSQZ}IZP}MZP}DM}IZP}K@G_)=target完全匹配

## 弯路 / 陷阱

提交9种flag变体全accepted=False,疑平台flag另有格式或目标串含特殊符号}[@_,缺正确flag格式线索

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
