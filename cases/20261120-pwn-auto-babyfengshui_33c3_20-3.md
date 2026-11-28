# 20261120 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

PWN堆风水题,env=1需靶机

## 突破口

start报ERR 409 agent_environment_limit,active_count=1/limit=1槽位被占

## 弯路 / 陷阱

平台仅1靶机槽且URL=None,PWN全系列无法交互,缺靶机入口

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
