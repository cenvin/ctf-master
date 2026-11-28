# 20261125 RE · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]ezpython

## 题目

- 来源：PCHAL-2026-4939（Easy）
- 题型：RE

## 信号

pyc前16字节key:yuanshen是假头,marshal从off16加载

## 突破口

exec模块打桩input捕获DES key=yuanshen IV=15736428

## 弯路 / 陷阱

DES-CBC解密data得flag,pycdc非反编译器走dis

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
