# 20261115 MISC · BUU SQL COURSE 1

## 题目

- 来源：PCHAL-2026-5318（Easy）
- 题型：MISC

## 信号

SPA前端JS藏接口content_detail.php?id=，id=-1回显[]，2列第2位回显

## 突破口

union读news库admin表拿admin明文密码，POST JSON登录login.php得flag

## 弯路 / 陷阱

web_sqli_union.py误判列数=1无果；登录须application/json，form返回res=0

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
