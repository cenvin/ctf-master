# 20261123 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

读库命中11次:APK native check是RC4,key=decode(decode(s)),decode自定义base64位运算+末尾反转

## 突破口

androguard逆出K方法常量:类名串}s+=4aur{>IA5w..,方法串+(#G*ad=,成功Toast=x)#;+)yJ3_

## 弯路 / 陷阱

l,密文56B@.data(3b000)f09010b7..

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
