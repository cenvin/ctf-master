# 20261128 WEB · [RCTF 2019]Nextphp

## 题目

- 来源：PCHAL-2026-0041（Easy）
- 题型：WEB

## 信号

eval($_GET[a])直注但disable_functions禁system/exec,ffi.enable=preload禁FFI

## 突破口

FLAG=not_flag诱饵,open_basedir=/var/www/html挡读真flag

## 弯路 / 陷阱

缺时间:open_basedir绕过链未调试完

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
