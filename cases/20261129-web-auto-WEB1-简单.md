# 20261129 WEB · WEB1[简单]

## 题目

- 来源：PCHAL-2026-2294（Easy）
- 题型：WEB

## 信号

GET/POST + md5 弱比较 + 反序列化三重门槛

## 突破口

md51=240610708、md52=QNKCDZO 让 md5 0e 弱相等；BUU 对象 input 用 R:2 引用 correct 同一 zval

## 弯路 / 陷阱

R:2 指第二个属性值，引用让 __destruct 里重新赋值的 correct 同步到 input

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
