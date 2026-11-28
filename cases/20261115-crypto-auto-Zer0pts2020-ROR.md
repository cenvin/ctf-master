# 20261115 CRYPTO · [Zer0pts2020]ROR

## 题目

- 来源：PCHAL-2026-1131（Easy）
- 题型：CRYPTO

## 信号

chall.py里c_i=pow(ror(m,i,b),e,N),N=2^a3^b7^c必为偶数

## 突破口

循环右移i位后x_i最低位=m第i位,N偶使c_i奇偶=x_i奇偶,逐行取c_i&1拼出m

## 弯路 / 陷阱

别去求未知e与N;壳zer0pts须换flag{},题名l34st_s1gn1f1c4nt_b1t即提示

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
