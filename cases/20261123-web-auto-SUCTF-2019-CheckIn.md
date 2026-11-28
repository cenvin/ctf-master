# 20261123 WEB · [SUCTF 2019]CheckIn

## 题目

- 来源：PCHAL-2026-1251（Easy）
- 题型：WEB

## 信号

SUCTF CheckIn上传拦<?

## 突破口

GIF89a头过exif图片检查,.user.ini设auto_prepend_file=shell.gif触发

## 弯路 / 陷阱

php标签用<script language=php>绕<?过滤

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
