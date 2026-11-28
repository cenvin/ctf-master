# 20261113 CRYPTO · [ACTF新生赛2020]crypto-rsa0

## 题目

- 来源：PCHAL-2026-1127（Easy）
- 题型：CRYPTO

## 信号

tar套zip伪加密(标志位0x0009)，清GP bit后解压得p,q明文

## 突破口

n0w_y0u_see_RSA

## 弯路 / 陷阱

zip bomb误报要手工改字节

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
