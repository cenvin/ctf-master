# 20261115 CRYPTO · [AFCTF2018]MagicNum

## 题目

- 来源：PCHAL-2026-1074（Easy）
- 题型：CRYPTO

## 信号

where_is_flag.txt是6行%.6f大浮点数,题名MagicNum暗示IEEE754位模式

## 突破口

double反解低位全0(打印精度丢失);struct.pack('<f',float(x))得afctf{sec_is_everywhere},按惯例包flag{}

## 弯路 / 陷阱

>f字节序错乱,<d/>d全乱码;afctf{}外壳须换成flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
