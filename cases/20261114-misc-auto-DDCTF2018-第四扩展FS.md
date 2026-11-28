# 20261114 MISC · [DDCTF2018]第四扩展FS

## 题目

- 来源：PCHAL-2026-0526（Easy）
- 题型：MISC

## 信号

jpg尾部嵌10MB ext4镜像(block4096)+内藏加密zip file.txt

## 突破口

binwalk定位ext4@0x2B1B9E,debugfs读出file.zip,EXIF GPS=40.04319763,116.27787018

## 弯路 / 陷阱

binwalk按1024估算致镜像截断;zip密码未破(试UUID/GPS148格式),缺思路非缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
