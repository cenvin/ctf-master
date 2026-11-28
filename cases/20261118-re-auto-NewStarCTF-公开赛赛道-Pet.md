# 20261118 RE · [NewStarCTF 公开赛赛道]Petals Level Up (easy)

## 题目

- 来源：PCHAL-2026-4873（Easy）
- 题型：RE

## 信号

flag{md5(input)},输入须32字符,变换后memcmp target@0x4020

## 突破口

库命中Petals(target^0xE6)但升级版变换变了,0x1439逐字节ror+xor(0x71/73/64/7a)+0x1209混淆

## 弯路 / 陷阱

target=b379f170...,PIE+strip,gdb基址下断未成功,时间到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
