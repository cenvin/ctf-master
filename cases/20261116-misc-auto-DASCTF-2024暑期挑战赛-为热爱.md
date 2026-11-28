# 20261116 MISC · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]EZ_zip

## 题目

- 来源：PCHAL-2026-4586（Easy）
- 题型：MISC

## 信号

zip套娃320层

## 突破口

修 namelen3->7+method store->deflate 提取320.zip,pyzipper逐层爆1字节密码,320密码逆序拼成循环key

## 弯路 / 陷阱

AES-256-ECB key是64hex循环节非16字节,flag本身DASCTF{}不需再包flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
