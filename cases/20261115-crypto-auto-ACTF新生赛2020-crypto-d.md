# 20261115 CRYPTO · [ACTF新生赛2020]crypto-des

## 题目

- 来源：PCHAL-2026-1125（Easy）
- 题型：CRYPTO

## 信号

hint指C数据格式,encryptedkey.txt七个%.6f浮点;easydes.zip加密

## 突破口

double低28位尾数全0判为float提升,pack('<f')得zip密码;pyDes载入给定Kn解密出actf{...}

## 弯路 / 陷阱

别按double取8字节;deskey是********不必爆破,Kn已固定;壳actf换flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
