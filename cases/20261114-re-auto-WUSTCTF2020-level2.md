# 20261114 RE · [WUSTCTF2020]level2

## 题目

- 来源：PCHAL-2026-0867（Easy）
- 题型：RE

## 信号

静态链接ELF无节头,strings见UPX! 3.95壳

## 突破口

flag直接留在壳内明文串wctf2020{Just_upx_-d},不用脱壳

## 弯路 / 陷阱

提交要去掉wctf2020外壳只留Just_upx_-d

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
