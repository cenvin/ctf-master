# 20261123 MISC · [Tomcat]Tomcat8+ Weak Password && Backend Getshell Vulnerability

## 题目

- 来源：PCHAL-2026-5423（Easy）
- 题型：MISC

## 信号

vulhub Tomcat8弱口令tomcat:tomcat登manager

## 突破口

PUT上传jsp war的shell.jsp,root权限env里直接读FLAG

## 弯路 / 陷阱

陷阱:manager/text要PUT非POST,URL从environment接口取非start输出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
