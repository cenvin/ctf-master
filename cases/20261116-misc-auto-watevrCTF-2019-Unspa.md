# 20261116 MISC · [watevrCTF 2019]Unspaellablle

## 题目

- 来源：PCHAL-2026-0556（Easy）
- 题型：MISC

## 信号

129K 剧本 STARGATE SG1 Children Of The Gods，词里被故意插字母（cawrds=cards 加 w）

## 突破口

与 IMSDb 原文 diff 提取 34 处插入字母，wp 给 watevr{icantspeel_tiny.cc/2qtdez}

## 弯路 / 陷阱

不是字频或行距隐写，本机无字典难复现 diff，提交要把 watevr{} 改包 flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
