# 20261116 CRYPTO · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]FindPrime

## 题目

- 来源：PCHAL-2026-3840（Easy）
- 题型：CRYPTO

## 信号

30个l=q*P+r共享512位P,N=P*Q已知

## 突破口

HNP格:Q*l_i≡r_i*Q mod N,LLL恢复Q得P;e含gcd1337需AMM开方+CRT

## 弯路 / 陷阱

陷阱:e与phi不互素(7*191),mod P与mod Q开方数不同

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
