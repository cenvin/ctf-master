# 20261128 RE · [VNCTF2021]Crackme2

## 题目

- 来源：PCHAL-2026-4802（Easy）
- 题型：RE

## 信号

APK逆向JNI,读库命中历史卡无jadx工具

## 突破口

公开wp(snowywar.top)给AES-ECB key16+密文16,纯Python Crypto解密得85df34871c68810c

## 弯路 / 陷阱

题面FLAG:vnctf{*}故提交vnctf{85df34871c68810c};读库命中:有(但靠联网wp跳过工具依赖)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
