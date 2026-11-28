# 20261125 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

PDF追踪点题:两样本6位码240632/123325,需Deda解黄点得8位safe码→base32→TOTP登录

## 突破口

读库命中上次因靶机DNS失效+缺Deda判定不可解;本轮靶机new-authent.ctf.insecurity-insa.fr DNS不通HTTP000

## 弯路 / 陷阱

缺联网靶机+缺Deda工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
