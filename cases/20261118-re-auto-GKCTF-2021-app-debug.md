# 20261118 RE · [GKCTF 2021]app-debug

## 题目

- 来源：PCHAL-2026-0937（Easy）
- 题型：RE

## 信号

Android native TEA+反调试:TracerPid检测换真key

## 突破口

联网取key=[9,7,8,6] delta=0x458BCD42,解密得GKcTFg0再md5

## 弯路 / 陷阱

注意末尾\x00不算入md5,md5('GKcTFg0')才对

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
