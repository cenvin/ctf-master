# 20261122 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

PyInstaller+UPX打包Python3.10，常量flag/pub_key/input/You are right

## 突破口

RSA题e,n极大且接近，WP指Wiener攻击，main.pyc已提取

## 弯路 / 陷阱

缺python3.10反编译工具+Wiener脚本，时间不足未跑维纳

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
