# 20261126 WEB · [PWNHUB 公开赛 2018]傻 fufu 的工作日

## 题目

- 来源：PCHAL-2026-0037（Easy）
- 题型：WEB

## 信号

文件上传md5命名,index.php.bak是PHPJiaMi加密源码,容器php:5.6-cli可用

## 突破口

eval->echo替换后因乱码中文变量名在CLI locale下Undefined variable解码失败,需专用解密工具

## 弯路 / 陷阱

库多条卡PHPJiaMi解密+上传绕过,缺正确编码环境的解密脚本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
