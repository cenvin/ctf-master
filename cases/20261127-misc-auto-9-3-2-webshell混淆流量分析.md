# 20261127 MISC · [9.3.2 webshell混淆流量分析]webshell流量分析

## 题目

- 来源：PCHAL-2026-5143（Easy）
- 题型：MISC

## 信号

菜刀webshell流量pcapng,提取到目录列表flag.txt(17字节)与hello.zip(内含40字节加密flag.txt)

## 突破口

zip flag=0x1真加密,常见密码不中,pcap脚本不支持pcapng格式

## 弯路 / 陷阱

缺时间:剩不到2分钟需收尾,未爆破zip密码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
