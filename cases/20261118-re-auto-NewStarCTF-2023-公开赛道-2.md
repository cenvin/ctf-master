# 20261118 RE · [NewStarCTF 2023 公开赛道]R4ndom

## 题目

- 来源：PCHAL-2026-4910（Easy）
- 题型：RE

## 信号

ELF64 PIE,srand(种子=字符串NewStar整数0x7261745377654e)固定rand序列

## 突破口

每字符(temp=(c+rand%255)&255)查256字节置换表Table[temp]比42字节密文,逆表+减rand%255还原

## 弯路 / 陷阱

陷阱:and那步是恒等,Table在.data@0x4020非rodata

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
