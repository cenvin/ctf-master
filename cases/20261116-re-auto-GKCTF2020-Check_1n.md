# 20261116 RE · [GKCTF2020]Check_1n

## 题目

- 来源：PCHAL-2026-4794（Easy）
- 题型：RE

## 信号

32位exe模拟XP开机,密码HelloWorld,flag.txt是假flag,base64提示试试打砖块

## 突破口

可疑串2i9Q8...实为base58,解码直接得flag{f5dfd0f5-0343-4642-8f28-9adbb74c4ede},本地验证一致

## 弯路 / 陷阱

假flag和打砖块都是障眼不必真玩;是base58不是base64

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
