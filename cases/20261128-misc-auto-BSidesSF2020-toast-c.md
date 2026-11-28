# 20261128 MISC · [BSidesSF2020]toast-clicker2

## 题目

- 来源：PCHAL-2026-0575（Easy）
- 题型：MISC

## 信号

APK含JNI:encryptedStringFromJNI返回base64串MwDxTPEv...,keyStringFromJNI拼12字符49c9b7118e61

## 突破口

dex用AES/ECB/PKCS5Padding,试md5/sha256/hex等key变体均非flag

## 弯路 / 陷阱

缺jadx反编译MainActivity点击逻辑,疑似key需运行时条件

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
