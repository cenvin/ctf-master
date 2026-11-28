# 20261114 MISC · [NewStarCTF 2023 公开赛道]3-溯源

## 题目

- 来源：PCHAL-2026-4531（Easy）
- 题型：MISC

## 信号

pcap是冰蝎webshell流量,POST /1.php体为纯base64密文

## 突破口

按rebeyond/e45e329feb5d925b做AES128-CBC/ECB均乱码,首块恒定说明前缀为cmd=

## 弯路 / 陷阱

缺工具:需冰蝎4.0的密钥派生/IV前缀规则

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
