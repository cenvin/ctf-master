# 20261116 RE · [RoarCTF2019]polyre

## 题目

- 来源：PCHAL-2026-0670（Easy）
- 题型：RE

## 信号

ELF64 stripped，strings有Input/Correct!/Wrong!，OLLVM控制流平坦化

## 突破口

CRC64逆运算：6组8字节各逆64次(奇数异或0xB0004B7679FA26B3再右移补高位)得flag{6ff29390...}

## 弯路 / 陷阱

缺deflat.py与D-810去平坦化，照搬公开CRC64逆算法自算；尾部空格填充需trim

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
