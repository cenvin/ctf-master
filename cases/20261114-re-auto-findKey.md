# 20261114 RE · findKey

## 题目

- 来源：PCHAL-2026-0640（Easy）
- 题型：RE

## 信号

GUI PE32,提示只在资源对话框,strings只有flag{}和pdb路径

## 突破口

推测是MD5两段拼接(findKey经典)

## 弯路 / 陷阱

无明文md5/宽字符线索,资源对话框需ResourceHacker,本机无工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
