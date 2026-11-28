# 20261128 WEB · [BJDCTF2020]The mystery of ip

## 题目

- 来源：PCHAL-2026-1362（Easy）
- 题型：WEB

## 信号

flag.php 把客户端 IP 原样渲染进 Smarty 模板；X-Forwarded-For: {{7*7}} 回显 49 确认 SSTI

## 突破口

X-Forwarded-For: {{system('cat /flag')}} 直接读动态 flag，一次提交通过

## 弯路 / 陷阱

X-Real-IP 不生效，只有 X-Forwarded-For/Client-IP 进模板；先确认模板渲染再上命令，别先扫 payload 字典

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

信号页把客户端 IP 原样渲染进模板，先假设是模板注入而非头欺骗白名单；{{7*7}}→49 确认 Smarty 渲染后，才用 system 读 flag。X-Real-IP 无变化说明它不进模板，属于排除依据。
