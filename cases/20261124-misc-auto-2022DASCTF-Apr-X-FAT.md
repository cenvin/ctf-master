# 20261124 MISC · [2022DASCTF Apr X FATE 防疫挑战赛]fake QR, real QR

## 题目

- 来源：PCHAL-2026-4410（Easy）
- 题型：MISC

## 信号

25个MicroQR拼成图,zxingcpp解出的都是诱饵文本

## 突破口

真flag藏在QR纠错冗余rawbits里,翻转bit取字节拼zlib流解压

## 弯路 / 陷阱

WP直接给出zlib串789c7371...解压即flag,缺boofcv没自己提rawbits

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
