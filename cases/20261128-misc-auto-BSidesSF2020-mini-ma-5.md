# 20261128 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

37层套娃:base64/gzip/morse/decimal/hex/oct/url分层

## 突破口

按官方encoder.py的STACK精确逆序解码,注意morse字典方向

## 弯路 / 陷阱

提交要去掉CTF{}只留内容再包flag{},前两种格式被拒

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
