# 20261120 MISC · [VNCTF2022公开赛]Strange flag

## 题目

- 来源：PCHAL-2026-4393（Easy）
- 题型：MISC

## 信号

蚁剑流量,flag是超深嵌套空目录树(tree命令回显)

## 突破口

库无命中,WebSearch命中官方WP:这是Folders esolang,按Npos比较生成二进制转字节

## 弯路 / 陷阱

CSDN脚本得错位串,官方WP给正确字节序,得vnctf{d239...}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
