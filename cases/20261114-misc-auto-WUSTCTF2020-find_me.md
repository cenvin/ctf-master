# 20261114 MISC · [WUSTCTF2020]find_me

## 题目

- 来源：PCHAL-2026-3961（Easy）
- 题型：MISC

## 信号

jpg EXIF的XPComment是U+28xx盲文点字串,Artist=52HeRtz

## 突破口

WP确认盲文密文与本题一致,qqxiuzi盲文解码得wctf2020{y$0$u_f$1$n$d$_M$e$e$e$e$e}→flag{}

## 弯路 / 陷阱

run_stego只扫LSB/forensic无果;flag在EXIF元数据不在像素;盲文需在线解码器

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
