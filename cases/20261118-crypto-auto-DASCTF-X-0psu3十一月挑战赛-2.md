# 20261118 CRYPTO · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]MathFactor

## 题目

- 来源：PCHAL-2026-3838（Easy）
- 题型：CRYPTO

## 信号

512位素数p=x²+t1y²由范数递推生成

## 突破口

p-1光滑→Pollard p-1分解n,再Pohlig-Hellman解64901^(m^flag)

## 弯路 / 陷阱

BSGS负指数实现有bug改用sympy discrete_log

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
