# 20261116 CRYPTO · [NewStarCTF 公开赛赛道]吉奥万·巴蒂斯塔·贝拉索先生的密码

## 题目

- 来源：PCHAL-2026-3770（Easy）
- 题型：CRYPTO

## 信号

密文pqcq{} Hint keylen=3 题名贝拉索即Vigenere

## 突破口

已知明文头flag{反推3位密钥kfc，仅字母推进key

## 弯路 / 陷阱

run_crypto.py误把原文当flag；按绝对位置计key会错乱

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
