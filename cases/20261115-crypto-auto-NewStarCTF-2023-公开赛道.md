# 20261115 CRYPTO · [NewStarCTF 2023 公开赛道]babyrsa

## 题目

- 来源：PCHAL-2026-3812（Easy）
- 题型：CRYPTO

## 信号

babyrsa源码:n=15个32bit素数连乘,e=65537,给出n与c

## 突破口

rsa_extra.py未分解;手写Pollard-rho递归得15因子,phi=∏p^(a-1)(p-1),d=e^-1 mod phi解密得flag{us4_s1ge_t0_cal_phI}

## 弯路 / 陷阱

32bit素数试除不可行须用rho;phi要按因子重数算;解出的串已自带flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
