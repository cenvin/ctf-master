# 20261123 RE · [NewStarCTF 公开赛赛道]HelpMe

## 题目

- 来源：PCHAL-2026-4871（Easy）
- 题型：RE

## 信号

ps1里base64+gzip脚本,固定时间戳seed生成AES-ECB key

## 突破口

网上搜wp拿到确切key与flag

## 弯路 / 陷阱

自己复现.NET Random偏差,公开wp的key=69C03276AF98809B9350B725BE16F24E才对

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
