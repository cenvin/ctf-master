# 20261116 CRYPTO · [Dest0g3 520迎新赛]babyRSA

## 题目

- 来源：PCHAL-2026-3750（Easy）
- 题型：CRYPTO

## 信号

py附件q=next_prime(p)、给n与c大整数

## 突破口

p/q相邻素数，rsa_attacks.py三参数走fermat分解直接出明文

## 弯路 / 陷阱

rsa_extra.py主脚本未分解成功，别死磕改走兜底

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
