# 20261124 MISC · [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法信息

## 题目

- 来源：PCHAL-2026-4371（Easy）
- 题型：MISC

## 信号

pcapng含蚁剑流量,HTTP响应里652c82c+原始zip

## 突破口

tshark follow tcp raw只取服务器方向重组zip,7z提取pdf

## 弯路 / 陷阱

PDF每个obj字典首字母拼flag,注意<<5Filter无斜杠会漏字符

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
