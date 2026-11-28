# 20261117 WEB · [BJDCTF2020]Easy MD5

## 题目

- 来源：PCHAL-2026-1361（Easy）
- 题型：WEB

## 信号

BJDCTF EasyMD5三层:ffifdyop绕md5(,true)注入

## 突破口

GET magic hash QNKCDZO/s878926199a过弱比较

## 弯路 / 陷阱

POST数组param1[]=1&param2[]=2绕md5强比较,flag=CTF2{uuid}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
