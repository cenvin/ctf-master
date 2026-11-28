# 20261126 PWN · picoctf_2018_buffer overflow 1

## 题目

- 来源：PCHAL-2026-1767（Easy）
- 题型：PWN

## 信号

32位ELF,gets溢出,有win函数读flag.txt(库命中overflow2同类)

## 突破口

偏移0x28+4=44,payload=A*44+win@0x80485cb,SSL socket连靶机

## 弯路 / 陷阱

start返回URL=None,需从环境API取access_urls里的host:9999

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
