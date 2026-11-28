# 20261119 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ansic

## 题目

- 来源：PCHAL-2026-4478（Easy）
- 题型：MISC

## 信号

APK:assets/flag.zip含flag.jpg+pwEncode.class,需JWT密钥W1lm(头像OCR+爆破HS256)

## 突破口

pwEncode维吉尼亚mllw得bptsd作隐写密码

## 弯路 / 陷阱

flag.zip真加密,W1lm/bptsd均失败,末段隐写+OCR链过长超预算,缺OCR精度

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
