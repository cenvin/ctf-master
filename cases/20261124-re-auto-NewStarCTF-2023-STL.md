# 20261124 RE · [NewStarCTF 2023]STL

## 题目

- 来源：PCHAL-2026-4918（Easy）
- 题型：RE

## 信号

C++ string验证,长度44,reverse后相邻xor

## 突破口

逆val^(val<<15)得4字节组,再从后往前逆s[i]^=s[i+1],最后reverse

## 弯路 / 陷阱

substr(i*4,4)[0]取小端32位整数;目标数组是开头11个movabs常量

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
