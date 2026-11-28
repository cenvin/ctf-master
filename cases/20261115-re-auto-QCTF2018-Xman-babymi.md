# 20261115 RE · [QCTF2018]Xman-babymips

## 题目

- 来源：PCHAL-2026-0779（Easy）
- 题型：RE

## 信号

MIPS mipsel 32位ELF,算法是逐字节移位+异或混合,.rodata有32字节目标数组

## 突破口

目标数组已完整提取,且发现前5字节51 7c 6a 7b 67对应flag{

## 弯路 / 陷阱

capstone MIPS模式解码异常(只出2条),无mips objdump,算法逆推未对上

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
