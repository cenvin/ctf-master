# 20261116 RE · [NewStarCTF 2023 公开赛道]easy_enc

## 题目

- 来源：PCHAL-2026-4911（Easy）
- 题型：RE

## 信号

PE32+，提示Input flag(format:A-Z a-z)与flag is flag{your input}

## 突破口

四层加密ROT13/+加NewStarCTF密钥/按位取反/乘52，按enc1逐字节爆破出BruteForce...

## 弯路 / 陷阱

enc1字节序列未以明文存于文件find=-1，缺IDA动调，改走公开writeup算法爆破

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
