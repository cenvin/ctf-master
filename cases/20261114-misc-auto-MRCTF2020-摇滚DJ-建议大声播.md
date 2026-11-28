# 20261114 MISC · [MRCTF2020]摇滚DJ（建议大声播放

## 题目

- 来源：PCHAL-2026-3953（Easy）
- 题型：MISC

## 信号

48k/mono/36.9s wav,时长吻合Robot36 SSTV一帧,频谱图为规则调制条纹无文字

## 突破口

疑SSTV隐写;本机sstv包仅编码器无解码CLI/entry_point,未装qsstv

## 弯路 / 陷阱

specgram与strings无flag,缺SSTV解码工具且预算将尽,未解出图

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
