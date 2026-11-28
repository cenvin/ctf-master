# 20261118 MISC · [ThinkPHP]5-Rce

## 题目

- 来源：PCHAL-2026-5425（Easy）
- 题型：MISC

## 信号

ThinkPHP5 RCE,invokefunction+call_user_func_array+system回显有效

## 突破口

env里FLAG=CTF2{d96f4677-5a09-425e-aac6-4bf582ced05f},原样提交(CTF2壳)

## 弯路 / 陷阱

/flag不存在,find误报多,env直接读出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
