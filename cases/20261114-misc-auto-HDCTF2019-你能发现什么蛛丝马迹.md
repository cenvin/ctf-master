# 20261114 MISC · [HDCTF2019]你能发现什么蛛丝马迹吗

## 题目

- 来源：PCHAL-2026-0480（Easy）
- 题型：MISC

## 信号

128MiB内存镜像；UTF-16见flag.png及.lnk，13个PNG头均不完整

## 突破口

wp:AES-CBC key=Th1s_1s_K3y00000 iv=1234567890123456 解二维码串得flag

## 弯路 / 陷阱

无volatility、内存PNG碎片化carve失败；本地AES按PKCS7切padding误显空

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
