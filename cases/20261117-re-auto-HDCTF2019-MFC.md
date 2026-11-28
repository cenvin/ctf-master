# 20261117 RE · [HDCTF2019]MFC

## 题目

- 来源：PCHAL-2026-0649（Easy）
- 题型：RE

## 信号

vmp壳MFC程序,密文藏xspy句柄括号里

## 突破口

DES-ECB key取{I am a Des Key}前8字节解出

## 弯路 / 陷阱

无Windows环境不能发消息,离线DES复验即可

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
