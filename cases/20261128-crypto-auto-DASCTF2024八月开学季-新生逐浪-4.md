# 20261128 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

Curve25519类ECDH泄漏sb/r高位100bit

## 突破口

A_i=retbar(BR)构造HNP格LLL得w高92bit,中间相遇补低36bit验wG=WB

## 弯路 / 陷阱

LLL的w低36bit不准,必须借B_pub_W爆破,浮点Babai溢出改整数CVP

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
