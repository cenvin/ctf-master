# 20261118 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

HCTF2018 admin,经典Unicode碰撞注册admın(U+0131)登成admin

## 突破口

注册页有/code验证码图,tesseract OCR识别率低(4位但常出5位)未稳定注册

## 弯路 / 陷阱

flask session伪造需secret_key,时间到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
