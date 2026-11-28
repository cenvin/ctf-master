# 20261124 RE · checkinre

## 题目

- 来源：PCHAL-2026-0945（Easy）
- 题型：RE

## 信号

checkinre ELF签到,strings见flag{3e9H片段+4个32bit常量

## 突破口

objdump看main用movabs小端拼栈,struct.pack还原完整flag

## 弯路 / 陷阱

陷阱:立即数按小端解,拆成Q/I/H多段

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
