# 20261116 RE · [MRCTF2020]VirtualTree

## 题目

- 来源：PCHAL-2026-0874（Easy）
- 题型：RE

## 信号

附源码,replace()把doit占位0x401510换成list函数并把walkB换walkA

## 突破口

walkA右左根序异或buff,再14次add/xor/sub,z3反推key

## 弯路 / 陷阱

陷阱:sub用abs有多解,源码注释@_7r3e_f0r_fuNN!是真key;平台要flag{}包裹纯key

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
