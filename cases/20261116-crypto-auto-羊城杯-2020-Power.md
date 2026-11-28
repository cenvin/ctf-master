# 20261116 CRYPTO · [羊城杯 2020]Power

## 题目

- 来源：PCHAL-2026-1185（Easy）
- 题型：CRYPTO

## 信号

n=p^4q未给 有dp和c及素数y c1=2^x mod y x=2019p^2+2020p^3+2021p^4

## 突破口

枚举k令p=(e*dp-1)/k+1为素数 m<p故c^dp mod p=m 无需q和n

## 弯路 / 陷阱

rsa_extra.py --dp失败 y是素数非模数 c1仅验证p GWHT{}改flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
