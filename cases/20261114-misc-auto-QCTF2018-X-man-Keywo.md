# 20261114 MISC · [QCTF2018]X-man-Keyword

## 题目

- 来源：PCHAL-2026-0543（Easy）
- 题型：MISC

## 信号

图上写keyword:lovekfc；RGBA图LSB头部藏PVSF{vVckHejqBOVX9C1c13GFfkHJrjIQeMwf}

## 突破口

关键词表LOVEKFC+ABDGHIJMNPQRSTUWXY做单表替换得QCTF{cCge...}

## 弯路 / 陷阱

run_stego没报flag是因密文不含flag字样，需自己看LSB头

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
