# 20261114 CRYPTO · [BSidesSF2019]slashslash

## 题目

- 来源：PCHAL-2026-1097（Easy）
- 题型：CRYPTO

## 信号

zip注释SevenPinLock0123456,内为Salted__开头openssl enc密文

## 突破口

以注释串作密码,-md md5解AES-128-CBC得CTF{always_add_comments}

## 弯路 / 陷阱

原题是CTF{}格式,平台要求改包flag{}提交

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
