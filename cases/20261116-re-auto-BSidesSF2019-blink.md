# 20261116 RE · [BSidesSF2019]blink

## 题目

- 来源：PCHAL-2026-0798（Easy）
- 题型：RE

## 信号

APK的classes.dex里r2d2类藏base64 jpeg

## 突破口

用strings提取data:image/jpeg;base64串解码成图,图上CTF{PUCKMAN}

## 弯路 / 陷阱

平台要flag{PUCKMAN}去掉CTF前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
