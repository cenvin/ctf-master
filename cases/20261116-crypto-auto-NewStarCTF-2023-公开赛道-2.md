# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]Vigenère

## 题目

- 来源：PCHAL-2026-3805（Easy）
- 题型：CRYPTO

## 信号

密文pqcq{}标准Vigenere，flag{为已知明文

## 突破口

flag{→pqcq定密钥kfc，解得Bellaso意大利语明文

## 弯路 / 陷阱

classical.py频率分析短文本噪声大未命中，改手写已知明文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
