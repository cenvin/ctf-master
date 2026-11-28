# 20261128 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

20MB JPG图种FFD9后真加密ZIP flag=0x9注释Wings_of_freedom

## 突破口

内层jpg明文=外层前58841字节但deflate流非标准zlib差3字节无法复现

## 弯路 / 陷阱

bkcrack用JPEG头明文是假阳性key解压inflate失败历史9轮均卡

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
