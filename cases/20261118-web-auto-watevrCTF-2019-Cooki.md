# 20261118 WEB · [watevrCTF-2019]Cookie Store

## 题目

- 来源：PCHAL-2026-1384（Easy）
- 题型：WEB

## 信号

Flask session未签名,base64解cookie得{money:50}

## 突破口

改money=999999重编码,POST /buy id=2买Flag Cookie

## 弯路 / 陷阱

flag在Set-Cookie的history里,注意931a不是931e别抄错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
