# 20261114 MISC · [QCTF2018]X-man-A face

## 题目

- 来源：PCHAL-2026-0542（Easy）
- 题型：MISC

## 信号

缺左上/左下定位符的二维码PNG(X-man-A face)

## 突破口

wp:补定位符扫码得KFBVIRT3...=，base32解码QCTF{Pretty_Sister_Who_Buys_Me_Lobster}去前缀包flag{}，本地验证

## 弯路 / 陷阱

本机无扫码/PS工具，二维码修复靠wp给的串，未本地复现补图

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
