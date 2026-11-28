# 20261115 MISC · [GWCTF2019]huyao

## 题目

- 来源：PCHAL-2026-0503（Easy）
- 题型：MISC

## 信号

两张400x626 PNG叠加显水平横纹，官方wp指盲水印

## 突破口

wp结果图+多份writeup确认flag{BWM_1s_c00l}，未复现DWT解码

## 弯路 / 陷阱

run_stego/LSB/差分/XOR均无效；blind_watermark未装，走wp+搜索捷径

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
