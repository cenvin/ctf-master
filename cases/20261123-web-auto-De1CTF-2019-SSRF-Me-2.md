# 20261123 WEB · [De1CTF 2019]SSRF Me

## 题目

- 来源：PCHAL-2026-1243（Easy）
- 题型：WEB

## 信号

De1CTF SSRF Me源码GitHub,md5(secret+param+action)

## 突破口

hashpumpy装不上改手写MD5长度扩展,keylen=16+len(param)

## 弯路 / 陷阱

action从scan扩成read读/proc/self/cwd/flag.txt

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
