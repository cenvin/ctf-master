# 20261114 CRYPTO · [GUET-CTF2019]NO SOS

## 题目

- 来源：PCHAL-2026-1043（Easy）
- 题型：CRYPTO

## 信号

49个Unicode符号.-–…—，题名NO SOS提示不是摩斯

## 突破口

映射.→0 -→1 …→000 –→11 —→111拼65位；5位一组培根解码得flagisguetkkp

## 弯路 / 陷阱

crypto_chain.py morse直解不认Unicode横线；当摩斯会卡死

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
