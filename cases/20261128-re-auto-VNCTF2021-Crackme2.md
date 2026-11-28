# 20261128 RE · [VNCTF2021]Crackme2

## 题目

- 来源：PCHAL-2026-4802（Easy）
- 题型：RE

## 信号

Android APK Crackme2,libnative-lib.so用strcpy/strlen做native校验

## 突破口

dex仅vnctf{资源串,校验在ARM64 so

## 弯路 / 陷阱

陷阱:需objdump逆向ARM64逻辑,剩4分钟不够;缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
