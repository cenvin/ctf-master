# 20261126 CRYPTO · [DASCTF 2024最后一战｜寒夜破晓，冬至终章]矩阵创造师

## 题目

- 来源：PCHAL-2026-3887（Easy）
- 题型：CRYPTO

## 信号

题面明说QTRU且给了privkey.npz

## 突破口

私钥含f/f_p,NTRU解密row@f中心化modq再f_p中心化modp出0/1比特

## 弯路 / 陷阱

首解漏modp中间层出乱码,补上后little端解码去长度头

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
