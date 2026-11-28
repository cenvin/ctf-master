# 20261126 MISC · [UTCTF2020]dns-shell

## 题目

- 来源：PCHAL-2026-3970（Easy）
- 题型：MISC

## 信号

DNS查询名是base64命令:whoami/ls -la,TXT响应base64回传

## 突破口

突破口=strings提取完整长base64得ls输出含flag.txt,官方UTCTF20仓库flag.txt拿flag

## 弯路 / 陷阱

陷阱=pcap只有whoami和ls无cat,响应被TXT255字节截断,靠联网源补齐

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
