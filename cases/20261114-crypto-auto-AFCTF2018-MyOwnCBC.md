# 20261114 CRYPTO · [AFCTF2018]MyOwnCBC

## 题目

- 来源：PCHAL-2026-1063（Easy）
- 题型：CRYPTO

## 信号

MyOwnCBC.py把上一块密文当AES-256密钥(非标准CBC)，cipher=53个32字节块

## 突破口

从i=1起Pi=AES_ECB_dec(C(i-1),Ci)直解；尾部得afctf{Don't_be_fooled_by_yourself}去前缀包flag{}

## 弯路 / 陷阱

首块随机key不可解但flag在后段；路由表无CBC脚本，纯手写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
