# 20261119 WEB · [HCTF 2018]admin

## 题目

- 来源：PCHAL-2026-0057（Easy）
- 题型：WEB

## 信号

HCTF2018 admin经典Unicode碰撞admın(U+0131)登admin,验证码session base64可解

## 突破口

库精确命中解法

## 弯路 / 陷阱

靶机start返回409 active_count=1/limit=1槽位被上题Http占用,ERR不重试,时间不足

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
