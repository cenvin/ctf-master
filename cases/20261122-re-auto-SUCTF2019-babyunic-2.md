# 20261122 RE · [SUCTF2019]babyunic

## 题目

- 来源：PCHAL-2026-0674（Easy）
- 题型：RE

## 信号

MIPS字节码func用unicorn模拟,第一阶段x[i]=rol8(x[i],3)^i,第二阶段巨型±累加式对比常量

## 突破口

playbook称42元方程组需z3

## 弯路 / 陷阱

能运行babyunic但手工解析7196行MIPS超时,缺时间建z3约束

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
