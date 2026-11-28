# 20261120 MISC · [2021DASCTF实战精英夏令营暨DASCTF July X CBCTF 4th]Nuclear wastewater

## 题目

- 来源：PCHAL-2026-4355（Easy）
- 题型：MISC

## 信号

二维码被RGB污染,扫码得假flag

## 突破口

非白即黑还原+词频统计通道值得密码theKEYis:#R@/&p~!

## 弯路 / 陷阱

零宽隐写得ctrix提示,CitrixCTX1解码2次(中间UTF16)得flag,库无同类从头推

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
