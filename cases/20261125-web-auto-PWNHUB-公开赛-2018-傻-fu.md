# 20261125 WEB · [PWNHUB 公开赛 2018]傻 fufu 的工作日

## 题目

- 来源：PCHAL-2026-0037（Easy）
- 题型：WEB

## 信号

文件上传题index.php.bak是PHPJiaMi加密,upfile字段+文件双字段

## 突破口

上传jpg成功返回upload/md5.jpg但静态不执行PHP,.htaccess/pHp/%00全被拦

## 弯路 / 陷阱

缺思路解密PHPJiaMi源码审上传逻辑,4分钟不够

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
