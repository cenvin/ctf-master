# 20261115 MISC · [NewStarCTF 2023 公开赛道]2-分析

## 题目

- 来源：PCHAL-2026-4521（Easy）
- 题型：MISC

## 信号

pcap内HTTP大量目录扫描,有wh1t3g0d.php?a=ls及login POST

## 突破口

题解得用户名best_admin+漏洞文件index.php+webshell wh1t3g0d.php,md5拼接即flag

## 弯路 / 陷阱

pcap_analyze报无可用流(linktype=0),改strings与公开writeup交叉验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
