# 20261118 MISC · BabyAlgorithm

## 题目

- 来源：PCHAL-2026-5052（Easy）
- 题型：MISC

## 信号

ELF64 stripped,输入45字符,key=Nu1Lctf233,0x400874用RC4加密输入比45字节密文

## 突破口

objdump提取密文c621cabf...,RC4(key,密文)得n1book{us1nG_f3atur3s...}包flag{}提交accepted

## 弯路 / 陷阱

基本算法=RC4对称解密

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
