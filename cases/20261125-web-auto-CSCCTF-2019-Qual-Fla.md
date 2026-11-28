# 20261125 WEB · [CSCCTF 2019 Qual]FlaskLight

## 题目

- 来源：PCHAL-2026-1459（Easy）
- 题型：WEB

## 信号

Flask SSTI search参数{{7*7}}=49

## 突破口

warning子类popen命令执行,find定位/flasklight/coomme_geeeett_youur_flek读flag

## 弯路 / 陷阱

env里FLAG=not_flag是假flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
