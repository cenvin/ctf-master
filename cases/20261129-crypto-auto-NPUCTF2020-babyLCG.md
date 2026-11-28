# 20261129 CRYPTO · [NPUCTF2020]babyLCG

## 题目

- 来源：PCHAL-2026-2269（Easy）
- 题型：CRYPTO

## 信号

附件给出 LCG 的 a/b/m 与 20 个 state>>64 的高位泄漏

## 突破口

用 fpylll 构造 HNP 嵌入格恢复低位 l0，再推 s21..s23 作 AES key/IV 解密

## 弯路 / 陷阱

索引要从 s1 起算；encrypt 的三次 next 对应 s21/s22/s23，偏移一位就解出乱码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
