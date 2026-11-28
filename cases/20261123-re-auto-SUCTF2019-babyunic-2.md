# 20261123 RE · [SUCTF2019]babyunic

## 题目

- 来源：PCHAL-2026-0674（Easy）
- 题型：RE

## 信号

读库命中5次:Unicorn模拟MIPS func,LD_PRELOAD=un.so.1 hook;主程序memcmp结果168B@0x101ffa00对target42个u32

## 突破口

逆出主程序:输入写0x101ffb00,MIPS执行0x400000-0x40706c,结果168B;target42u32提取(fo0x2020)含负数

## 弯路 / 陷阱

变换x[i]=rol8(x[i],3)^i+巨型累加方程组需z3,目标矩阵未知,缺时间重建,库卡5次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
