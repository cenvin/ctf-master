# 20261118 MISC · [ThinkPHP]5.0.23-Rce

## 题目

- 来源：PCHAL-2026-5426（Easy）
- 题型：MISC

## 信号

ThinkPHP5.0.23 RCE:s=captcha+POST _method=__construct filter[]=system/RCE

## 突破口

vulhub正确PoC非invokefunction,env里FLAG=CTF2{...}

## 弯路 / 陷阱

invokefunction路由全404走弯路,环境上限需先DELETE旧靶机

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
