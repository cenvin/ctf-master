# 20261119 RE · [NewStarCTF 公开赛赛道]Petals Level Up (easy)

## 题目

- 来源：PCHAL-2026-4873（Easy）
- 题型：RE

## 信号

花指令+输入32字节,flag=md5(input)

## 突破口

突破口:LD_PRELOAD hook memcmp拿到变换A与密文B(0x4020),table[i]=~(i^len),len=32

## 弯路 / 陷阱

缺时间:逐位置爆破32字符超预算,密文b379f170...

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
