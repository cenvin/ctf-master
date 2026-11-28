# 20261119 MISC · [DASCTF八月挑战赛]stealer

## 题目

- 来源：PCHAL-2026-4362（Easy）
- 题型：MISC

## 信号

pcapng大量DNS查询走ctf.com.cn隧道,子域是PNG的base64变体

## 突破口

tshark导dns.qry.name去重按时间拼接,-.分隔*替+得332KB PNG(1226x817),图上flag

## 弯路 / 陷阱

陷阱:手写0误读成D致9次失败,联网WP确认末尾07ab0,小写纯hex提交

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
