# 20261125 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印机黄点追踪码+DOPPLER题:样例PDF印6位TOTP(240632/123325),历史C程序暴力反推8位seed=83427324

## 突破口

突破口已得seed但靶机new-authent.ctf.insecurity-insa.fr HTTP000失效且seed非flag,无法在线登录拿flag

## 弯路 / 陷阱

缺联网靶机:seed已知却无处提交,跳过

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
