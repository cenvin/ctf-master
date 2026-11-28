# 20261123 RE · [GKCTF2020]WannaReverse

## 题目

- 来源：PCHAL-2026-4799（Easy）
- 题型：RE

## 信号

读库命中:RSA私钥解密得数字串30776159..是AES密钥非flag

## 突破口

库卡在编码;Web查WP立假设:Encry文件=WannaReverse头+base64(RSA密文256B)+尾部96B裸AES密文

## 弯路 / 陷阱

AES-ECB(key=32B数字串)解密尾部得UTF-16LE flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
