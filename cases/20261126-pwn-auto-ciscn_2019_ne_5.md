# 20261126 PWN · ciscn_2019_ne_5

## 题目

- 来源：PCHAL-2026-0212（Easy）
- 题型：PWN

## 信号

栈溢出GetFlag的strcpy偏移76覆盖ret

## 突破口

突破口=密码administrator选1写log选4触发;libc6_2.27-0ubuntu2_i386 lsm1 8d90/sys3d1f0/sh17e0af;ret到system@plt可起sh;必须修正saved ebp(偏移72)为无null的bss地址否则参数错乱

## 弯路 / 陷阱

陷阱=printf回显payload;sh读到固定残留ent_r未取到flag,差shell交互时机

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
