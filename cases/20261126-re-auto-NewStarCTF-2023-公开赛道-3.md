# 20261126 RE · [NewStarCTF 2023 公开赛道]Let's Go

## 题目

- 来源：PCHAL-2026-4921（Easy）
- 题型：RE

## 信号

Go二进制AES-CBC,密文hex在二进制

## 突破口

key=NewStar!NewStar!,iv经init异或得

## 弯路 / 陷阱

WEaFS@0x13重复

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
