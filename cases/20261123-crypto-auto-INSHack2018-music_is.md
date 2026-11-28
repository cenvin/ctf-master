# 20261123 CRYPTO · [INSHack2018]music_is_frequency

## 题目

- 来源：PCHAL-2026-1115（Easy）
- 题型：CRYPTO

## 信号

儿歌乐谱+非DER私钥,字节全<=127

## 突破口

XOR头得101011101=349=音符F频率,用32音符频率循环异或恢复PEM

## 弯路 / 陷阱

raw模式rsa_padding_mode:none解密,INSA内层需改flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
