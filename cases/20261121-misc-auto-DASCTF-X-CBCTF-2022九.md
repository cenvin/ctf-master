# 20261121 MISC · [DASCTF X CBCTF 2022九月挑战赛]Sign_in

## 题目

- 来源：PCHAL-2026-4442（Easy）
- 题型：MISC

## 信号

信号:文件反转是word残缺歌词+维吉尼亚,md5前四位5613

## 突破口

突破口:残缺词hylqeygvs维吉尼亚密钥TREX得ohhtlhcyz,脑洞补OHHH+爆破得OHHHCBCTF,md5即flag

## 弯路 / 陷阱

陷阱:提交的是md5(串)不是串本身,web检索拿到爆破思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
