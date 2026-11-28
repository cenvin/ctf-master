# 20261118 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

Unicode欺骗ᴬdmin→Admin→admin,但反复调试重复注册占用了Admin/ADMIN且丢失密码

## 突破口

验证码可从session直接base64解出不需OCR

## 弯路 / 陷阱

session密钥随机无法伪造,自陷死路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
