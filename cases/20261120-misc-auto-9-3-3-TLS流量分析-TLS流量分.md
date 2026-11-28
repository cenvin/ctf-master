# 20261120 MISC · [9.3.3 TLS流量分析]TLS流量分析

## 题目

- 来源：PCHAL-2026-5144（Easy）
- 题型：MISC

## 信号

pcapng含TLS加密HTTP,另有HTTP POST上传sslkey.log

## 突破口

提取25行keylog用tshark -o tls.keylog_file解密TLS

## 弯路 / 陷阱

解出api.ctfhub.com登录响应JSON里account=flag{e3364403651e775bfb9b3ffa06b69994}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
