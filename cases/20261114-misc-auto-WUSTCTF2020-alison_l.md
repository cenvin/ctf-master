# 20261114 MISC · [WUSTCTF2020]alison_likes_jojo

## 题目

- 来源：PCHAL-2026-3962（Easy）
- 题型：MISC

## 信号

嵌套zip→boki.jpg/jljy.jpg；题面Alison is a pretty girl

## 突破口

wp:boki尾部zip密码888866→beisi.txt三层base64得killerqueen→outguess解jljy.jpg出flag

## 弯路 / 陷阱

本机无ARCHPR/outguess，zip爆破与outguess均靠wp未本地复现

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
