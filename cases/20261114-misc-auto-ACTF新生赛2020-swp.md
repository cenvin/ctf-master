# 20261114 MISC · [ACTF新生赛2020]swp

## 题目

- 来源：PCHAL-2026-3919（Easy）
- 题型：MISC

## 信号

tar→wget.zip→wget.pcapng；HTTP响应application/zip含.flag.swp与flag(ELF)

## 突破口

tshark导出secret.zip，中央目录flag=0x0001伪加密清bit0解压，swp内strings得actf{}去前缀

## 弯路 / 陷阱

pcap_analyze.py报ValueError；直接carve混入264B块头；unzip误报需密码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
