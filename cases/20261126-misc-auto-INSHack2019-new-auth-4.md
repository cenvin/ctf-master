# 20261126 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印机DocumentColourTrackingDots追踪点+TOTP登录靶机题,给2张扫描图+PDF

## 突破口

readme要解8位safe code→base32 seed→TOTP→打印→扫描→登录,缺Deda/靶站

## 弯路 / 陷阱

陷阱:靶站new-authent.ctf.insecurity-insa.fr历史记录已失效HTTP000,需在线服务交互非4分钟可解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
