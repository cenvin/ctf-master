# 20261126 CRYPTO · [NPUCTF2020]Mersenne twister

## 题目

- 来源：PCHAL-2026-1170（Easy）
- 题型：CRYPTO

## 信号

NPUCTF MT变体

## 突破口

cipher每字符=md5(字符)XOR4个32位输出,已知前缀npuctf{

## 弯路 / 陷阱

233状态非标准624,需逆tempering+状态恢复+逐字符md5爆破,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
