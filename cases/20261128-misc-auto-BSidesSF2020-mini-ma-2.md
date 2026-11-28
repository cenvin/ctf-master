# 20261128 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

套娃tar:flag.txt=b64->b64->gzip->hex->gzip->b32->hex->gzip->b64->gzip->八进制->b64->gzip->hexlist->b85->gzip->...->ASCII列表->单表替换

## 突破口

已解到flag{f+8!...}末层替换密码

## 弯路 / 陷阱

陷阱:base32串是base64合法子集致误判,需按magic优先;末层单表替换未破解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
