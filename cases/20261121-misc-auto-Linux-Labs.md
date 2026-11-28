# 20261121 MISC · Linux Labs

## 题目

- 来源：PCHAL-2026-5319（Easy）
- 题型：MISC

## 信号

SSH root/123456动态端口Linux基础题

## 突破口

paramiko登录后读/etc/container_environment/FLAG

## 弯路 / 陷阱

/flag.txt仅1字节诱饵,真flag在容器环境变量

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
