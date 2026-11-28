# 20261117 CRYPTO · [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Yusa的密码学课堂——SEDSED

## 题目

- 来源：PCHAL-2026-3727（Easy）
- 题型：CRYPTO

## 信号

2轮自定义DES SEDSED,已知明密文testtest->77a35598c47aeea6

## 突破口

S盒差分每盒4候选,密钥调度PC2逆+两轮shift约束得4组子密钥,逐个解密flag密文找flag{开头

## 弯路 / 陷阱

陷阱:4组解都能复现已知对须逐一验证fl

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
