# 20261113 CRYPTO · [WUSTCTF2020]佛说：只能四天

## 题目

- 来源：PCHAL-2026-1149（Easy）
- 题型：CRYPTO

## 信号

佛曰经文361字,描述旧约新约,hint说凯撒不是最后一步

## 突破口

与佛论禅(加佛曰:前缀)→核心价值观→栅栏两次→凯撒位移3→base32得ni_hao_xiang_xiang_da_wo包flag{}

## 弯路 / 陷阱

run_crypto.py无佛曰解码且技能库无字表,靠公开writeup定位多层链;base32需补padding

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
