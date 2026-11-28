# 20261115 CRYPTO · [NewStarCTF 2023 公开赛道]babyxor

## 题目

- 来源：PCHAL-2026-3809（Easy）
- 题型：CRYPTO

## 信号

bx.py里flag逐字节^单字节key,注释给出密文hex

## 突破口

首字节e9对'f'推key=0x8f,全串异或得flag{x0r_15_symm3try_and_e4zy!!!!!!}

## 弯路 / 陷阱

crypto_chain.py xor把8f当ASCII串输出乱码,手算才对

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
