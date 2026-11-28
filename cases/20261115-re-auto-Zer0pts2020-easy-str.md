# 20261115 RE · [Zer0pts2020]easy strcmp

## 题目

- 来源：PCHAL-2026-0855（Easy）
- 题型：RE

## 信号

0x795处把strcmp的GOT改成0x6ea,自定义比较把输入按8字节减法

## 突破口

目标串0x8e0=zer0pts{...CENSORED...},.data 0x201060有4个8字节key,逆推chunk=target+key

## 弯路 / 陷阱

别被CENSORED骗了,原始串就是密文;flag前缀要去掉zer0pts

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
