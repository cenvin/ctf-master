# 20261121 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

PyInstaller打包Python3.10,UPX壳,reverse题实为RSA

## 突破口

e和n极大且接近→Wiener攻击恢复d;需解包pyc拿完整pub_key

## 弯路 / 陷阱

缺python3.10环境+Wiener实现时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
