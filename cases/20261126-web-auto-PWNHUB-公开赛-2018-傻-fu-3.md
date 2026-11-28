# 20261126 WEB · [PWNHUB 公开赛 2018]傻 fufu 的工作日

## 题目

- 来源：PCHAL-2026-0037（Easy）
- 题型：WEB

## 信号

index.php.bak是PHPJiaMi加密,count-1按数字键取jpg而end按插入序取php

## 突破口

POST数组upfile[1]=jpg+upfile[0]=php+上传木马写成.php

## 弯路 / 陷阱

上传成功访问拿到动态flag,WebSearch密钥绕过差异

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
