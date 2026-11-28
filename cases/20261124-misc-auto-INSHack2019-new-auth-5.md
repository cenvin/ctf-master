# 20261124 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印机运输点MIC+TOTP:样例PDF印6位TOTP code(240632/123325)+时间戳,暴力反推8位seed=83427324

## 突破口

C程序1亿次HMAC暴力双code验证成功解出seed

## 弯路 / 陷阱

缺思路/环境:需上传扫描图登录new-authent.ctf.insecurity-insa.fr拿flag,该站已失效(HTTP000),seed非flag,提交变体均错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
