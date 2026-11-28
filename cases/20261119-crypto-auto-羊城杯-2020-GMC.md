# 20261119 CRYPTO · [羊城杯 2020]GMC

## 题目

- 来源：PCHAL-2026-1187（Easy）
- 题型：CRYPTO

## 信号

GMC:c=y^2*x^bit mod N,x的Jacobi=-1,y^2=+1

## 突破口

突破口:算Jacobi(c,N),=-1则bit=1,无需分解N,逆long_to_bytes

## 弯路 / 陷阱

陷阱:flag二进制去前导0需按FLEN还原

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
