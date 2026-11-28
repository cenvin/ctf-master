# 20261128 WEB · [DASCTF 2024最后一战｜寒夜破晓，冬至终章]const_python

## 题目

- 来源：PCHAL-2026-3007（Easy）
- 题型：WEB

## 信号

/src泄露Flask源码,/ppicklee反序列化有黑名单拦os/system但漏subprocess

## 突破口

pickle __reduce__用subprocess.Popen将/flag覆盖写入app.py,再GET /src读回

## 弯路 / 陷阱

套路:输出不回显时改写源码文件再读

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
