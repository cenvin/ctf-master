# 20261121 PWN · [NewStarCTF 公开赛赛道]ret2libc

## 题目

- 来源：PCHAL-2026-3348（Easy）
- 题型：PWN

## 信号

fgets溢出偏移0x28,libc2.31偏移齐全puts/system/binsh

## 突破口

leak puts因stdout全缓冲延迟到下次输入才flush,返回main/_start都崩

## 弯路 / 陷阱

缺正确的二次输入flush时序,ret2libc卡在leak读取

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
