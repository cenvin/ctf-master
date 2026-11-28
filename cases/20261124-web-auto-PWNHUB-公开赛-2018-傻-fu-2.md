# 20261124 WEB · [PWNHUB 公开赛 2018]傻 fufu 的工作日

## 题目

- 来源：PCHAL-2026-0037（Easy）
- 题型：WEB

## 信号

文件上传题index.php.bak是PHPJiaMi加密,需解密审上传逻辑

## 突破口

上传jpg返回upload/随机名.jpg,upfile字段指定php名失败

## 弯路 / 陷阱

缺思路:PHPJiaMi解密耗时长,题面要求讲清解密原理,剩时不足4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
