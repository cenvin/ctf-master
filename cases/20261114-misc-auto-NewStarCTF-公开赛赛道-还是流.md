# 20261114 MISC · [NewStarCTF 公开赛赛道]还是流量分析

## 题目

- 来源：PCHAL-2026-4465（Easy）
- 题型：MISC

## 信号

题面flag{WebShell-Key值_机密文件内容}且Key非密码；pcap全HTTP含ctfsogood/aaa.php

## 突破口

wp判哥斯拉：密钥babyshell，Key=md5(babyshell)[:16]=421eb7f1b8e4b3cf，机密文件Godzilla1sS000Int3rEstIng

## 弯路 / 陷阱

pcap_analyze.py只出免责声明无结果；Key不是连接密码ctfsogood

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
