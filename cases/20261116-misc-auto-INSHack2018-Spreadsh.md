# 20261116 MISC · [INSHack2018]Spreadshit

## 题目

- 来源：PCHAL-2026-0603（Easy）
- 题型：MISC

## 信号

tar 内 description.md 提示隐藏内容，ods 看似空白但 content.xml 有 200 个 text:s 空格单元格

## 突破口

空格单元格组成点阵，染黑/调列宽读出 flag{3cf6463910edffb0}，wp 两处印证

## 弯路 / 陷阱

不是公式注入或白色字体，string-value 为 0 别以为没数据，字母须全小写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
