# 20261114 CRYPTO · [BJDCTF2020]伏羲六十四卦

## 题目

- 来源：PCHAL-2026-1083（Easy）
- 题型：CRYPTO

## 信号

64卦名+b=7,附仿射a*(x-97)+b与位移-5-i脚本

## 突破口

伏羲先天卦序转索引再两层base64,逆位移并爆破a=11得明文串

## 弯路 / 陷阱

格式要保留bjd前缀,须提交flag{bjdcongratulationsongettingtheflag}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
