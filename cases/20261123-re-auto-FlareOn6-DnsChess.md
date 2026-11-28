# 20261123 RE · [FlareOn6]DnsChess

## 题目

- 来源：PCHAL-2026-0702（Easy）
- 题型：RE

## 信号

读库无命中,Web查WP立假设

## 突破口

DNS响应IP筛首位127+末位偶,第三段低4位=回合序,第二段=XOR key;15轮key从pcap独立派生(53,215,..141)

## 弯路 / 陷阱

ChessAI.so全局30字节密文795AB8..每2字节配key异或得LooksLikeYouLockedUpTheLookupZ

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
