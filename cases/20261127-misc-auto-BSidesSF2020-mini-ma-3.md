# 20261127 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

tar内flag.txt是多层base64/gzip套娃

## 突破口

连剥5层后出现49965字节均匀随机数据,无魔数,binwalk/brotli/lz4/zstd/XOR均失败

## 弯路 / 陷阱

缺思路:第5层未知封装,可能是pickle/marshal/加密

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
