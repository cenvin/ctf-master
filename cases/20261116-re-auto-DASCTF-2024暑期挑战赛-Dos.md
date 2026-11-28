# 20261116 RE · [DASCTF 2024暑期挑战赛]DosSnake

## 题目

- 来源：PCHAL-2026-4978（Easy）
- 题型：RE

## 信号

16位DOS MZ汇编,IDA不能反编译;字符串DASCTF交叉引用

## 突破口

enc逐字节XOR循环key=DASCTF(i%6),得DASCTF{H0wfUnnytheDosSnakeis!!!}

## 弯路 / 陷阱

enc数组含前导0导致按顺序对不齐,直接搜wp验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
