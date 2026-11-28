# 20261114 MISC · [2022DASCTF Apr X FATE 防疫挑战赛]SimpleFlow

## 题目

- 来源：PCHAL-2026-4409（Easy）
- 题型：MISC

## 信号

pcapng蚁剑流量,响应含Yes,this is the flag file+PK0304加密flag.zip

## 突破口

WP确认tcp.stream50的base64命令zip -P PaSsZiPWorD,用密码解压得DASCTF{f3f32f434eddbc6e6b5043373af95ae8}→flag{}

## 弯路 / 陷阱

明文响应的And the flag is:后是[S]/[E]占位(假),真flag在加密zip;pcap_analyze不支持pcapng

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
