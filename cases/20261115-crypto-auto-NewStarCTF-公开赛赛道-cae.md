# 20261115 CRYPTO · [NewStarCTF 公开赛赛道]caeser

## 题目

- 来源：PCHAL-2026-3766（Easy）
- 题型：CRYPTO

## 信号

synt{uvfgbevpny_pvcure_vf_ihyarenoyr}典型ROT13形态

## 突破口

ROT13回转得flag{historical_cipher_is_vulnerable}

## 弯路 / 陷阱

run_crypto.py路由命中但无有效输出，实为手推ROT13，非缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
