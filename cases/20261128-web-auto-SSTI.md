# 20261128 WEB · SSTI

## 题目

- 来源：PCHAL-2026-5041（Easy）
- 题型：WEB

## 信号

GET password 参数原样回显；{{7*7}}→49 且 {{config}} 完整打印，确认 Jinja2 SSTI

## 突破口

lipsum.__globals__['os'].environ['FLAG'] 直接读平台注入的环境变量 flag

## 弯路 / 陷阱

/flag 文件不存在/不可读，popen('cat /flag') 空；动态 flag 放在容器环境变量 FLAG 里，先枚举 environ 比猜文件路径快

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

password 参数回显且 {{7*7}} 计算，是 Jinja2 渲染的直接证据。先枚举环境而非猜文件路径：os.listdir('/') 与 environ 一次就看出 /flag 不存在、FLAG 是注入进来的动态值。
