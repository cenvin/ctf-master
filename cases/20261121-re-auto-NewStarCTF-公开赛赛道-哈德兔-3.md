# 20261121 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

信号:APK native check,libcheck.so的RC4,key=decode(decode(s)),密文56字节@0x3b000

## 突破口

突破口:库有线索但decode是native SIMD base64+反转,androguard本环境跑不起来

## 弯路 / 陷阱

陷阱:so依赖bionic libc,缺可运行Android环境+缺时间,库已卡3次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
