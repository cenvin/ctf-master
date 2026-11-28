# 20261114 CRYPTO · [ACTF新生赛2020]crypto-classic1

## 题目

- 来源：PCHAL-2026-1123（Easy）
- 题型：CRYPTO

## 信号

tar含hint键盘串+vigenere.zip密文SRLU{...}

## 突破口

键盘围栏得circle解zip,密钥SP按全字符位置推进解维吉尼亚

## 弯路 / 陷阱

密钥按含标点全字符位置计数非仅字母,前缀改flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
