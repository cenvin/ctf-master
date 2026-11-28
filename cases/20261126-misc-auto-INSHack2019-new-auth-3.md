# 20261126 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印机追踪点+TOTP种子爆破:PDF时间戳1556512424/1556565272对应码240632/123325,C程序爆破得seed=83427324

## 突破口

突破口=HMAC-SHA1 8位ASCII seed双时间戳校验唯一

## 弯路 / 陷阱

陷阱=站点new-authent已DNS失效拿不到登录flag,seed非flag本体

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
