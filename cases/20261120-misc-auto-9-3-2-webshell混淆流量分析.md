# 20261120 MISC · [9.3.2 webshell混淆流量分析]webshell流量分析

## 题目

- 来源：PCHAL-2026-5143（Easy）
- 题型：MISC

## 信号

蚁剑webshell流量pcapng,base64命令列目录见flag.txt(17字节)与hello.zip

## 突破口

提取传输的zip含flag.txt但内容40字节密文二进制,需进一步解密

## 弯路 / 陷阱

缺解密线索且超预算,flag未还原

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
