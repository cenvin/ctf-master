# 20261118 WEB · [网鼎杯 2018]Fakebook

## 题目

- 来源：PCHAL-2026-0046（Easy）
- 题型：WEB

## 信号

Fakebook注册登录后view.php?no=数字型注入

## 突破口

union/**/select 1,2,3,序列化UserInfo(blog=file:///var/www/html/flag.php)触发SSRF

## 弯路 / 陷阱

iframe里base64即flag.php源码,平台flag格式CTF2{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
