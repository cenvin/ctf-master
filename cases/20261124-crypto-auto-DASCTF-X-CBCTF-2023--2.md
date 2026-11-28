# 20261124 CRYPTO · [DASCTF X CBCTF 2023｜无畏者先行]EzRSA

## 题目

- 来源：PCHAL-2026-3825（Easy）
- 题型：CRYPTO

## 信号

Jacobi符号逐位恢复p+FraklinReiter相关消息攻击恢复q

## 突破口

jacobi(2,n1)=-1时c二次剩余推断p比特,(x+noise1)^e1-c1与(x+noise2)^e2-c2求GCD得q

## 弯路 / 陷阱

陷阱:padding尾部32随机字节要截掉

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
