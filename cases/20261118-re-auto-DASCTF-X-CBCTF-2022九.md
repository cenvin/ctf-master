# 20261118 RE · [DASCTF X CBCTF 2022九月挑战赛]landing

## 题目

- 来源：PCHAL-2026-4850（Easy）
- 题型：RE

## 信号

exe里flag{nizaikanshenme?}是假flag

## 突破口

真flag藏在try-catch跳转跳过的main代码,花指令nothing=base64+1

## 弯路 / 陷阱

密文xor0x12每位-1解base64后(c-1)^0x22得真flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
