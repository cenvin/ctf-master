# 20261118 MISC · [GKCTF2020]code obfuscation

## 题目

- 来源：PCHAL-2026-4325（Easy）
- 题型：MISC

## 信号

撕裂二维码+JS混淆:binwalk分离加密包,二维码拼回扫得base(gkctf)

## 突破口

gkctf经base58得密码CfjxaPF解压,JS替换密码表还原flag

## 弯路 / 陷阱

联网确认同题flag{w3lc0me_4o_9kct5}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
