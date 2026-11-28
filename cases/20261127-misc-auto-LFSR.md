# 20261127 MISC · LFSR

## 题目

- 来源：PCHAL-2026-5069（Easy）
- 题型：MISC

## 信号

LFSR题给32步后state=0x155a796b,mask末位1故逆推bit0需b=new XOR parity(upper&mask)

## 突破口

逆32次得seed=0x5f3759df(Quake魔数),flag=n1book{5f3759df}

## 弯路 / 陷阱

首版逆推假设bit0=new致错,修正后正推验证通过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
