# 20261116 MISC · [Dest0g3 520迎新赛]StrangeTraffic

## 题目

- 来源：PCHAL-2026-4414（Easy）
- 题型：MISC

## 信号

pcapng 是 Modbus/TCP 循环流量，寄存器值 1..10；完整 base64 不在包内，片段散在每个循环尾

## 突破口

wp 给出拼接串 RGVzdDBn... base64 解码得 Dest0g3{31A5BEA6-...}

## 弯路 / 陷阱

pcap_analyze 不支持 pcapng，别被 NetBIOS 的 A-P 编码名称串误导，Dest0g3 系列留原前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
