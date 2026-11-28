# 20261129 WEB · [CISCN2019 华北赛区 Day1 Web1]Dropbox

## 题目

- 来源：PCHAL-2026-2264（Easy）
- 题型：WEB

## 信号

注册登录后有 upload/download/delete，download.php 用 POST filename

## 突破口

路径穿越与常见注入均未命中，10 分钟规则跳过

## 弯路 / 陷阱

记账：先上传样本确认文件存放路径再谈任意读

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
