# 20261115 RE · [MRCTF2020]PixelShooter

## 题目

- 来源：PCHAL-2026-0863（Easy）
- 题型：RE

## 信号

APK是Unity包,逻辑在assets/bin/Data/Managed/Assembly-CSharp.dll

## 突破口

UTF-16字符串里直接有MRCTF{Unity_1S_Fun_233},无需反IL

## 弯路 / 陷阱

Unity题的flag常明文躺在dll的US堆,先strings -e l再谈decompile

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
