# 20261119 RE · [FlareOn4]greek_to_me

## 题目

- 来源：PCHAL-2026-0704（Easy）
- 题型：RE

## 信号

自修改PE,读1字节key爆破,异或+0x22解0x79字节,Fletcher校验0xFB5E

## 突破口

突破口:WP/key=0xA2,flag=et_tu_brute_force@flare-on.com

## 弯路 / 陷阱

陷阱:需包flag{},Answer非flag{}原文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
