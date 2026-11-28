# 20261116 RE · [WMCTF2020]easy_apk

## 题目

- 来源：PCHAL-2026-0915（Easy）
- 题型：RE

## 信号

APK+arm64 so，init_array反调试kill，check是ZUC对称算法

## 突破口

动调拿v16密钥流与密文异或=W3lcomeT0WMCTF!_*Fu2^_AnT1_32E3$

## 弯路 / 陷阱

无手机无IDA，全靠writeup数组交叉验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
