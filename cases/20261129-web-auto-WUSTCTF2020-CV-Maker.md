# 20261129 WEB · [WUSTCTF2020]CV Maker

## 题目

- 来源：PCHAL-2026-2303（Easy）
- 题型：WEB

## 信号

注册表单 Name/Age/Email/Number/Password，响应有 mysqli_set_charset 警告

## 突破口

注入无回显差异，10 分钟规则跳过

## 弯路 / 陷阱

记账：警告泄露路径但无数据面

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
