# 20261114 MISC · [BSidesSF2019]table-tennis

## 题目

- 来源：PCHAL-2026-0562（Easy）
- 题型：MISC

## 信号

pcapng含46个ICMP ping发往多个Google IP,payload非填充而是HTML碎片

## 突破口

tshark拼接ICMP payload得HTML,内含atob的base64解出CTF{JustAS0ngAb0utP1ngP0ng}

## 弯路 / 陷阱

pcap_analyze.py不支持pcapng;串含数字0易看错,须程序化生成flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
