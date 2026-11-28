# 20261114 MISC · [WUSTCTF2020]girlfriend

## 题目

- 来源：PCHAL-2026-3959（Easy）
- 题型：MISC

## 信号

嵌套zip→girlfriend.wav(44.1k双声道42s)；题面I want a girl friend、用wctf2020{}提交

## 突破口

FFT按能量分段测DTMF高低频得999*666*88*2*...，按*分组T9九宫格还原YOUAREMYGIRLFRIENDS

## 弯路 / 陷阱

路由表无DTMF脚本需自写FFT；7777=键7按4次S；平台答案去wctf2020前缀包flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
