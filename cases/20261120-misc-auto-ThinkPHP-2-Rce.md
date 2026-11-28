# 20261120 MISC · [ThinkPHP]2-Rce

## 题目

- 来源：PCHAL-2026-5424（Easy）
- 题型：MISC

## 信号

ThinkPHP2.1 RCE,vulhub 2-rce的preg_replace /e漏洞

## 突破口

库提示WebSearch得PoC s=/Index/index/name/${@phpinfo()},靶机URL是tcp端口非None

## 弯路 / 陷阱

phpinfo环境区_ENV[FLAG]直接读出CTF2{}原样提交

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
