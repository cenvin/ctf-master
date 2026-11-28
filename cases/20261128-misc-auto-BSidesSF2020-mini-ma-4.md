# 20261128 MISC · [BSidesSF2020]mini-matroyshka

## 题目

- 来源：PCHAL-2026-0576（Easy）
- 题型：MISC

## 信号

tar内flag.txt是多层套娃:base64/gzip/hex/base32/八进制/hex列表/十进制列表/url/base85循环嵌套

## 突破口

自写通用解码器解到约29层后出现不规则二进制(0x25d1重复模式)卡住

## 弯路 / 陷阱

缺该层编码识别,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
