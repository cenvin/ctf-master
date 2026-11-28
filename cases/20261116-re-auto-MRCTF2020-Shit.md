# 20261116 RE · [MRCTF2020]Shit

## 题目

- 来源：PCHAL-2026-0873（Easy）
- 题型：RE

## 信号

C++源码:IAT hook IsDebuggerPresent+反调试

## 突破口

hook回调改key为akeyez,c=1,step=2推位移[3,16,13,4,19,11]

## 弯路 / 陷阱

注释里是假ks,要用带补码的真ks逆旋转

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
