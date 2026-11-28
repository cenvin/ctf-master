# 20261114 PWN · bjdctf_2020_babystack

## 题目

- 来源：PCHAL-2026-1970（Easy）
- 题型：PWN

## 信号

64位NoPIE无canary，scanf长度后read(0,[rbp-0x10],n)可溢出，buf到返回地址偏移24

## 突破口

长度填100，payload=A*24+p64(backdoor 0x4006e6)触发system(/bin/sh)读/flag

## 弯路 / 陷阱

平台限1个活跃靶机，start报409须传old=cid删旧环境；URL:None要查environment接口

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
