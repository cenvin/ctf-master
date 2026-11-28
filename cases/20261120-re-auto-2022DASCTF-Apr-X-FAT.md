# 20261120 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

PyInstaller+UPF题,pycdc反编译主逻辑:flag经RSA后每4字符分组过cup.encrypt比对大数组

## 突破口

cup在PYZ需py3.10提取+大n分解,链长

## 弯路 / 陷阱

超4分钟铁律,先收尾沉淀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
