# 20261119 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ansic

## 题目

- 来源：PCHAL-2026-4478（Easy）
- 题型：MISC

## 信号

APK+flag.zip链:assets/flag.zip密码=base64(W1lm)=VzFsbQ==,解出flag.jpg+pwEncode.class

## 突破口

pwEncode维吉尼亚key=mllw解密文pdexbd...得dstbsaysthepasswordisbptsd即隐写密码bptsd;flag.jpg明示flag藏在里面

## 弯路 / 陷阱

缺工具/思路:steghide(outguess)用bptsd均失败,outguess输出1059B随机数据,末段隐写工具不明,库已卡三次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
