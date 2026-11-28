# 20261124 CRYPTO · easyRSA

## 题目

- 来源：PCHAL-2026-3763（Easy）
- 题型：CRYPTO

## 信号

平台flag前缀与原题不一致

## 突破口

源码assert CBCTF但题面要求DASCTF{}——提交须换成DASCTF前缀

## 弯路 / 陷阱

CBCTF明文accepted=false,DASCTF才true;另收敛子需爆破d=r*qk+q(k-1)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
