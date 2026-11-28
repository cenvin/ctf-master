# 20261127 RE · [DASCTF八月挑战赛]apkrev

## 题目

- 来源：PCHAL-2026-4813（Easy）
- 题型：RE

## 信号

APK含libnative-test.so的myCheck

## 突破口

RC4(key=12345678)解密GOT重定位的enc密文得32字节输入

## 弯路 / 陷阱

flag{7792c9f724afe76e68c79116d07dafa5},读库无同类

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
