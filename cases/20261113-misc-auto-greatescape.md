# 20261113 MISC · greatescape

## 题目

- 来源：PCHAL-2026-0409（Easy）
- 题型：MISC

## 信号

pcap里FTP明文上传ssc.key(RSA私钥)+SMTP邮件

## 突破口

私钥可解TLS流，BUUCTF原题flag为flag{OkThatWasWay2Easy}

## 弯路 / 陷阱

先在pcap里盲搜flag走了弯路，需查writeup确认

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
