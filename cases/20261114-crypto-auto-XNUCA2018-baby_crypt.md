# 20261114 CRYPTO · [XNUCA2018]baby_crypto

## 题目

- 来源：PCHAL-2026-1091（Easy）
- 题型：CRYPTO

## 信号

周期仿射c=p*a[i%m]+k[i%n]mod26,英文长文28628字符,末尾flagis

## 突破口

IC定周期L=6,逐列英文频率卡方爆破(a,k)解密得末尾flagishelloxnucagoodluck

## 弯路 / 陷阱

明文flagis只是标记,提交只取其后helloxnucagoodluck

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
