# 20261115 MISC · [INSHack2019]Passthru

## 题目

- 来源：PCHAL-2026-0588（Easy）
- 题型：MISC

## 信号

pcap含大量CONNECT白名单域名+images.google.com;wp指sslkey解密后GET /searchbyimage的kcahsni参数

## 突破口

公开wp直接给flag{b274dddb2c7707ebe430dadcf1245c246713502d6e9579f00acd10a83f3da95e}

## 弯路 / 陷阱

附件缺sslkey.log无法本地解密;CONNECT前单字节是TLS密文非隐蔽信道

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
