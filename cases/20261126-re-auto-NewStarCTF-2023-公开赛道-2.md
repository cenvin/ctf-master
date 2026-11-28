# 20261126 RE · [NewStarCTF 2023 公开赛道]Let's Go

## 题目

- 来源：PCHAL-2026-4921（Easy）
- 题型：RE

## 信号

Go 64位PE,CBC加密+hex编码,有Please Input Your flag和64位hex串ee01674b13ff8d

## 突破口

逆向需定位main的key/iv/目标密文比对

## 弯路 / 陷阱

缺时间:Go符号 stripped难定位main加密参数,剩余预算不足强行逆

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
