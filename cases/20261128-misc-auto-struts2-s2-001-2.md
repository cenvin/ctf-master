# 20261128 MISC · [struts2]s2-001

## 题目

- 来源：PCHAL-2026-5429（Easy）
- 题型：MISC

## 信号

struts2 s2-001登录框username参数OGNL二次解析

## 突破口

%7B结合ProcessBuilder+HttpServletResponse写回显执行env拿到FLAG

## 弯路 / 陷阱

套路:先DELETE旧靶机释放409槽位,flag在环境变量CTF2{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
