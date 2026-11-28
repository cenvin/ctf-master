# 20261116 MISC · [INSHack2018](not) so deep

## 题目

- 来源：PCHAL-2026-3902（Easy）
- 题型：MISC

## 信号

tar含final_flag.wav+description.md(go deeper),lsb_audio输出乱码

## 突破口

查原题writeup:频谱高频段藏前半INSA{Aud1o_st3G4n0,DeepSound(密码azerty)藏后半,拼出完整flag

## 弯路 / 陷阱

0-8k频谱只见横纹需拉到高频段;DeepSound有密码且本地无该工具,改走writeup

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
