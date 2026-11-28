# 20261123 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

PyInstaller+UPX打包Python3.10,RSA每4字符分组过cup.encrypt比对大数组

## 突破口

库载需e/n极大用Wiener攻击恢复d,py3.10解包链长

## 弯路 / 陷阱

缺环境:py3.10+Wiener实现超时,4分钟内无法完成

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
