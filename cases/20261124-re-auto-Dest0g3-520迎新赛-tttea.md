# 20261124 RE · [Dest0g3 520迎新赛]tttea

## 题目

- 来源：PCHAL-2026-4839（Easy）
- 题型：RE

## 信号

exe里Welcome_to_Dest0g3字符串+0x40a01c起45字节密文

## 突破口

魔改XXTEA:delta=0x74746561,key=aett,MX用z>>6^y<<2,btea-11解密

## 弯路 / 陷阱

（未记录）

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
