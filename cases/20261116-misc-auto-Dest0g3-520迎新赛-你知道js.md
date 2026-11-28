# 20261116 MISC · [Dest0g3 520迎新赛]你知道js吗

## 题目

- 来源：PCHAL-2026-4429（Easy）
- 题型：MISC

## 信号

附件实为docx,正文base64→HTA manifest,JS用unescape写出HTML

## 突破口

二层HTML用color:white藏Brainfuck,执行得hex串,hex解码出Dest0g3{UUID}

## 弯路 / 陷阱

run_crypto.py自动编码链未直出(HTA非纯编码链);别停在HTML层,手读hex易错须用程序解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
