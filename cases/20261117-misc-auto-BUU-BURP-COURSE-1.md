# 20261117 MISC · BUU BURP COURSE 1

## 题目

- 来源：PCHAL-2026-5288（Easy）
- 题型：MISC

## 信号

HTTP 页面提示只能本地访问

## 突破口

GET 用 XFF 解锁登录框，POST 要换 X-Real-IP:127.0.0.1 才返回 flag

## 弯路 / 陷阱

XFF 对 POST 无效，别死磕一个头

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
