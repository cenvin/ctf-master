# 20261126 RE · [FlareOn1]Javascrap

## 题目

- 来源：PCHAL-2026-0718（Easy）
- 题型：RE

## 信号

PNG尾部藏PHP后门,IEND后接eval混淆

## 突破口

terms+order还原得base64链,PHP转义参数按十进制转ASCII得a11DOTthatDOTjava5crapATflareDASHonDOTcom

## 弯路 / 陷阱

DOT/AT/DASH替换得flag;误用八进制解码走弯路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
