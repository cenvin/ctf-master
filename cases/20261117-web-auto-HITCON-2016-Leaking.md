# 20261117 WEB · [HITCON 2016]Leaking

## 题目

- 来源：PCHAL-2026-0029（Easy）
- 题型：WEB

## 信号

WP命中:HITCON2016 Leaking,低版本Node Buffer未清零内存泄露

## 突破口

payload=?data=Buffer(500)循环请求38次内存残留读得hitcon{CTF2{uuid}}

## 弯路 / 陷阱

陷阱:提交只需内层CTF2{uuid},去hitcon外壳,flag{}包裹反而错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
