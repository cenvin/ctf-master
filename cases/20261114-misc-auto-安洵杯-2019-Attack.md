# 20261114 MISC · [安洵杯 2019]Attack

## 题目

- 来源：PCHAL-2026-0506（Easy）
- 题型：MISC

## 信号

pcap 里冰蝎式 webshell + lsass.dmp + s3cr3t.zip

## 突破口

pypykatz 提密码 W3lc0meToD0g3，pyzipper 解 AES zip

## 弯路 / 陷阱

tshark 导出的对象不是 zip，要手动 dechunk 重组

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
