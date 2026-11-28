# 20261113 MISC · [GXYCTF2019]gakki

## 题目

- 来源：PCHAL-2026-0520（Easy）
- 题型：MISC

## 信号

wolaopo.jpg的JPEG结束标记137448后藏79776B的rar,内含flag.txt

## 突破口

run_stego.py报尾部RAR;writeup给密码8864;解压后99775字乱码做字频统计得GXY{gaki_IsMyw1fe}换flag{}

## 弯路 / 陷阱

flag.txt不是base64多层编码;要按字符出现频次降序取前几位拼flag;4位密码是8864非上题8795

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
