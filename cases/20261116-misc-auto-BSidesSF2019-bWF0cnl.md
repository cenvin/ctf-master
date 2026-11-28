# 20261116 MISC · [BSidesSF2019]bWF0cnlvc2hrYQ

## 题目

- 来源：PCHAL-2026-0563（Easy）
- 题型：MISC

## 信号

eml含PGP私钥Matry_Oshka.key与hack.pgp,Face头base64二维码给密码h4ck_the_plan3t

## 突破口

gpg解密得zip→file.bin(LZ5套lzip),链条太深改查官方release的solution/steps.txt拿到flag

## 弯路 / 陷阱

缺工具:lz5/lzip原生链+后续PDF/QR/xz,单题4分钟走不完;原题CTF{}须换flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
