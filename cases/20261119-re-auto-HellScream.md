# 20261119 RE · HellScream

## 题目

- 来源：PCHAL-2026-0619（Easy）
- 题型：RE

## 信号

PE32看雪2016CM第19题,RSA模幂验证注册码,用户名写死www.51asm.com

## 突破口

base36大整数N,验证vericode^E mod N头=='Happy Birthday Buddy'尾接ok

## 弯路 / 陷阱

看雪WP算SN=274964845C...2D68C80C,flag{}包注册码命中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
