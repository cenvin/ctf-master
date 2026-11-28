# 20261116 PWN · ciscn_2019_es_2

## 题目

- 来源：PCHAL-2026-0215（Easy）
- 题型：PWN

## 信号

32位ELF，s[0x28]两次read(0,0x30)，printf(%s)可泄ebp，自带system@plt

## 突破口

首轮填满0x28泄露ebp算s=ebp-0x38，二次payload栈迁移到s执行system("/bin/sh")

## 弯路 / 陷阱

read仅0x30字节放不下链必须迁移；start报409环境上限，用old参数删旧容器

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
