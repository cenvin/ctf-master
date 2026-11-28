# 20261119 CRYPTO · [BSidesSF2020]haystack

## 题目

- 来源：PCHAL-2026-1108（Easy）
- 题型：CRYPTO

## 信号

chaffing/winnowing:pcap里>len+32候选(字节+16B签名),pyc反编译出chaff算法

## 突破口

读库无同类,联网查原题:MAC无counter同字节同签名,词频Counter找真实(byte,sig)对建映射解码

## 弯路 / 陷阱

弯路:纠结pyc里的key做HMAC验证(对不上),正解是频率分析不需key;flag原文CTF{}改flag{}提交

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
