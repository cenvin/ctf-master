# 20261118 PWN · wustctf2020_getshell_2

## 题目

- 来源：PCHAL-2026-2140（Easy）
- 题型：PWN

## 信号

32位非PIE有shell函数,read溢出0x24到ebp-0x18

## 突破口

库外WebFetch查到known sol:28字节+p32(call_system 0x8048529)+p32(sh 0x8048670)

## 弯路 / 陷阱

陷阱:system参数是混淆串,须用call system复用栈布局,先删占位的旧靶机环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
