# 20261122 RE · [FlareOn6]DnsChess

## 题目

- 来源：PCHAL-2026-0702（Easy）
- 题型：RE

## 信号

DNS查询藏国际象棋走法40步,DNS响应A记录127.x.x.x的buf[1]^table+buf[2]>>4+buf[3]>>1经ChessAI.getNextMove生成走法

## 突破口

ChessUI是GTK棋盘需走完40步显示字母,棋盘字母表未定位

## 弯路 / 陷阱

xvfb独立display无法自动点击,缺GUI自动化时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
