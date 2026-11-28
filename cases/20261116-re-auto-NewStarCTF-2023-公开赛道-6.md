# 20261116 RE · [NewStarCTF 2023 公开赛道]Petals

## 题目

- 来源：PCHAL-2026-4914（Easy）
- 题型：RE

## 信号

25字符passwd校验,memcpy目标在.data 0x4020

## 突破口

gdb实测证明T2≈identity,passwd=target^0xE6=66ccff#luotianyi#b074d58a,flag=md5

## 弯路 / 陷阱

手抄ror/xor链会算出乱码;花指令式变换直接上gdb差分校准

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
