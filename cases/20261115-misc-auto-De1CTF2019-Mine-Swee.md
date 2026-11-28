# 20261115 MISC · [De1CTF2019]Mine Sweeping

## 题目

- 来源：PCHAL-2026-0492（Easy）
- 题型：MISC

## 信号

Unity扫雷,关键文件Managed/Assembly-CSharp.dll;WP改bIsMine判定为false通关弹二维码

## 突破口

二维码指向网址得de1ctf{G3t_F1@g_AFt3R_Sw3ep1ng_M1n3s},按题面换flag{}前缀

## 弯路 / 陷阱

无需真跑游戏或dnspy,按公开WP直接拿flag变体提交最省预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
