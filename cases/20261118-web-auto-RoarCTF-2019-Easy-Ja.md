# 20261118 WEB · [RoarCTF 2019]Easy Java

## 题目

- 来源：PCHAL-2026-1301（Easy）
- 题型：WEB

## 信号

RoarCTF Easy Java,/Download?filename=GET有前缀限制改POST任意文件下载

## 突破口

下web.xml找FlagController类,下class用javap反编译

## 弯路 / 陷阱

构造函数里ldc base64 flag,解码CTF2{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
