# 20261114 MISC · [*CTF2019]otaku

## 题目

- 来源：PCHAL-2026-0483（Easy）
- 题型：MISC

## 信号

外层zip伪加密,中央目录谎报0x9可直接deflate出内层flag.zip;内层flag.png与last words.txt真ZipCrypto

## 突破口

缺工具:docx隐藏文字即last words.txt明文含300/88,须bkcrack已知明文攻击恢复密钥

## 弯路 / 陷阱

zip_diag/zip_real_crack均依赖未装的bkcrack,常见密码全不中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
