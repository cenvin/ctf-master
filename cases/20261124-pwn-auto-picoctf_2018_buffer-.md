# 20261124 PWN · picoctf_2018_buffer overflow 2

## 题目

- 来源：PCHAL-2026-1800（Easy）
- 题型：PWN

## 信号

32位ELF,gets溢出,win@0x80485cb需参数0xdeadbeef+0xdeadc0de

## 突破口

偏移0x6c+4=112,payload=A*112+win+ret+arg1+arg2

## 弯路 / 陷阱

start返回URL=None但环境API的access_urls有SSL地址,用ssl socket连拿flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
