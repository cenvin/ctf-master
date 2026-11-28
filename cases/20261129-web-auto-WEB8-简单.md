# 20261129 WEB · WEB8[简单]

## 题目

- 来源：PCHAL-2026-2297（Easy）
- 题型：WEB

## 信号

filter() 把 secure 替换为 secured（长度 +1），再 serialize/unserialize

## 突破口

username='secure'*31 + 注入序列化片段，长度差让解析器读到 password=hacker

## 弯路 / 陷阱

注入串长度必须等于 secure 重复次数，长度算错就 parse 失败

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
