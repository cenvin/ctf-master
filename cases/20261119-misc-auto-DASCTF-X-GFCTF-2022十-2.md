# 20261119 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ansic

## 题目

- 来源：PCHAL-2026-4478（Easy）
- 题型：MISC

## 信号

APK逆dex得check逻辑admin/md5[8:24],assets/flag.zip需JWT密钥base64(VzFsbQ==)解开,pwEncode.class维吉尼亚mllw解出bptsd

## 突破口

完整链:头像图逆镜像+RGB变换OCR出JWT→爆破HS256密钥W1lm→解zip→维吉尼亚密码bptsd

## 弯路 / 陷阱

末段flag藏在flag.jpg(steghide/outguess)密码bptsd均失败,差最后隐写一步,超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
