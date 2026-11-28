# 20261115 CRYPTO · [NCTF2019]Sore

## 题目

- 来源：PCHAL-2026-1061（Easy）
- 题型：CRYPTO

## 信号

task.py:52字母表维吉尼亚cipher=(p+key[i%L])%52,key=flag.strip('NCTF{}'),密文5703字母

## 突破口

classical.py(26表)无效;IC定长L=23,逐列英文频率+全文反推众数得key=vlbeunuozbpycklsjXlfpaq

## 弯路 / 陷阱

key内大写X为真非误判;二次提交NCTF{}触发ALREADY_SOLVED,平台认flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
