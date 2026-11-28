# 20261118 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK native check:libcheck.so的check是RC4,key=decode(decode(s)),decode是native位运算+末尾字节反转

## 突破口

库有完整线索,需androguard逆K方法+RC4解密

## 弯路 / 陷阱

x86 so可用但native逆向解密超剩余预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
