# 20261126 RE · [NewStarCTF 公开赛赛道]funnyOTL

## 题目

- 来源：PCHAL-2026-4863（Easy）
- 题型：RE

## 信号

64位C++ ELF,长度24前缀flag{}后缀},reverse后12轮随机交换+异或变换与全局enc比对

## 突破口

LD_PRELOAD hook strcmp拿enc;种子srand(time&0xf0..)=0x60000000逆向12轮再reverse

## 弯路 / 陷阱

备份t2在replace后读取顺序易错,按汇编逐条复现

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
