# 20261116 MISC · [RoarCTF2019]davinci_cipher

## 题目

- 来源：PCHAL-2026-0494（Easy）
- 题型：MISC

## 信号

缺思路:emoji↔字符映射表(即k3y)未定位

## 突破口

64码点39唯一,48个加密GET参数+80MB噪声,无flag/emoji关键词

## 弯路 / 陷阱

试过码点变换/参数拼接/RC4/XOR/图片carve;pcap_analyze不支持pcapng

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
