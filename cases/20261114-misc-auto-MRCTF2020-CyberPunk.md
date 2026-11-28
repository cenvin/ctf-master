# 20261114 MISC · [MRCTF2020]CyberPunk

## 题目

- 来源：PCHAL-2026-3947（Easy）
- 题型：MISC

## 信号

UPX壳x64 PE，压缩流露出中文当前时间/2077提示

## 突破口

upx -d脱壳得MRCTF{We1cOm3_70_cyber_security}，去前缀包flag{}

## 弯路 / 陷阱

未脱壳strings全是压缩乱码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
