# 20261127 WEB · [RCTF 2019]Nextphp

## 题目

- 来源：PCHAL-2026-0041（Easy）
- 题型：WEB

## 信号

eval($_GET[a]) RCE,disable_functions禁命令函数,open_basedir限/var/www/html

## 突破口

preload.php有Serializable类A,__unserialize触发run()->func(arg)任意单参调用

## 弯路 / 陷阱

构造器抛异常需反射/unserialize绕过;FLAG环境变量是not_flag;时间不足未读出真flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
