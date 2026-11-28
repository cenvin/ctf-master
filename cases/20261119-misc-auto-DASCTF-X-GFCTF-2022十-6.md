# 20261119 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ansic

## 题目

- 来源：PCHAL-2026-4478（Easy）
- 题型：MISC

## 信号

APK双击登录:user=admin,pwd=MD5(admin)[8:24]=7a57a5a743894a0e;assets/flag.zip加密+res/drawable/encode.jpg

## 突破口

逆picEncode(自洽0差异)还原JWT图,逐行OCR+base64解码得JWT含password字段

## 弯路 / 陷阱

zip密码未定,满预算需精确OCR JWT或爆破ZipCrypto

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
