# 20261115 CRYPTO · Iamclassical

## 题目

- 来源：PCHAL-2026-3544（Easy）
- 题型：CRYPTO

## 信号

古典组合:m1=base64反转得83ea...;m2=ADFGVX(36字符方阵,keyword helloadfgvx)

## 突破口

pip装pycipher用--target+PYTHONPATH绕PEP668;方阵upper后明文小写需还原拼m1+m2

## 弯路 / 陷阱

pycipher往返会吞数字致误判;平台需flag{}包裹

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
