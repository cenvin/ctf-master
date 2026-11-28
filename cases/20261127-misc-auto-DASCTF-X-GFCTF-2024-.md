# 20261127 MISC · [DASCTF X GFCTF 2024｜四月开启第一局]parser

## 题目

- 来源：PCHAL-2026-4576（Easy）
- 题型：MISC

## 信号

pcapng里上传rot13混淆shell.php,解开得xorDecrypt逻辑

## 突破口

还原cookie:ys=shell_exec,qd=cat /flag,pass=sha1(08067Sec)

## 弯路 / 陷阱

提取frame41响应base64用GETMYFLAG逆xor;曾抄错base64致3次失败,重提取得正解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
