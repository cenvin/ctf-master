# 20261126 RE · [DASCTF Sept X 浙江工业大学秋季挑战赛]easy_math

## 题目

- 来源：PCHAL-2026-4816（Easy）
- 题型：RE

## 信号

32位EXE,arr1/arr2/arr3/arrsum四段校验(uint64)

## 突破口

解线性方程组得F=0x1000000000,token1-3小端ascii为acci!}/he11o/_F1boN;输出按4bit转hex拼接

## 弯路 / 陷阱

缺arr[0]与transform递归(0x41cc90)求arr[4],wine缺kernel32.dll无法动态跑,超4分钟预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
