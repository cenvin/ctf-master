# 20261115 RE · [watevrCTF 2019]Timeout

## 题目

- 来源：PCHAL-2026-0794（Easy）
- 题型：RE

## 信号

generate()是死代码,main只delay+设can_continue

## 突破口

patch:alarm改60s+main尾部插call generate,跑出watevr{...}

## 弯路 / 陷阱

陷阱:直接跑无输出因flag从没被打印,得手动接上调用

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
