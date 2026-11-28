# 20261115 CRYPTO · [b01lers2020]safety_in_numbers

## 题目

- 来源：PCHAL-2026-1165（Easy）
- 题型：CRYPTO

## 信号

缺工具+缺思路

## 突破口

tgz含enc.py/pubkey.pem/flag.enc;e=65537,n=10000659bit(1.25MB),c=9894147bit,千万bit模数分解无解

## 弯路 / 陷阱

rsa_attacks.py因N参数超命令行上限失败;openssl取模数成功;小素数/1009/65537均不整除,疑ROCA型需Coppersmith

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
