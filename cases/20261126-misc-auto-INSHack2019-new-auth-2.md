# 20261126 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印追踪点yellow dots隐写需提取8位safe code做TOTP seed登录靶站

## 突破口

图像含黄色追踪点但无deda脚本,库记录已暴力出seed

## 弯路 / 陷阱

靶站new-authent.ctf.insecurity-insa.fr DNS不可解析HTTP000,缺外部交互环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
