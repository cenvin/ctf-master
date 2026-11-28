# 20261127 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519风格ECC+nonce高位泄露HNP格攻击

## 突破口

装了PARI/GP算出n(126位),用a0^-1归一化构造LLL格

## 弯路 / 陷阱

无sage,retbar仅65位破坏格;试多构造未出w,缺稳定HNP实现

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
