# 20261115 MISC · [GKCTF 2021]FireFox Forensics

## 题目

- 来源：PCHAL-2026-4023（Easy）
- 题型：MISC

## 信号

key4.db+logins.json,加密用户名/密码是ASN.1/3DES密文,hostname=ctf.g1nkg0.com

## 突破口

firefox_decrypt需NSS库失败;改用纯Python firepwd.py空主密码解出admin/GKCTF{9cf21dda-...}

## 弯路 / 陷阱

flag{}被拒而GKCTF{}原格式accepted;firefox_decrypt依赖libnss3沙箱缺;firepwd首次head截断输出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
