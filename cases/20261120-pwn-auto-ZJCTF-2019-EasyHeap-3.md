# 20261120 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

PWN堆利用Ubuntu16,需启动靶机交互

## 突破口

start返回ready=True但URL=None,无连接入口

## 弯路 / 陷阱

缺靶机URL:平台未分配访问地址,无法pwn,库已记录同陷阱

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
