# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

题名误导实为LCG+RSA17广播+AES,product24n/new24密文/old20个nextInt

## 突破口

读库命中Hastad+恢复JavaRandom种子重放probablePrime拿AESkey开17次方

## 弯路 / 陷阱

素数消耗难精确重放且末段generate_init_state近似单向,历史8次全卡超预算,缺完整重放环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
