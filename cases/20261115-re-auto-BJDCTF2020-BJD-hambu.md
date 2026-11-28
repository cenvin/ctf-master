# 20261115 RE · [BJDCTF2020]BJD hamburger competition

## 题目

- 来源：PCHAL-2026-0776（Easy）
- 题型：RE

## 信号

Unity游戏,Assembly-CSharp.dll只有两个串:DD01903921EA24941C26A48F2CEC24E0BB0E8CC7和BJDCTF{

## 突破口

SHA1(1001)=该常量,故原文1001,MD5(1001)=B8C37E33DEFDE51CF91E1E03E51657DA

## 弯路 / 陷阱

直接提交B8C37E大写版accepted=False,链路应是SHA1(md5hex)但算不出,需dnSpy看IL

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
