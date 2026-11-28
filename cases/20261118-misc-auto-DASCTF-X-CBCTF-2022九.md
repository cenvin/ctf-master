# 20261118 MISC · [DASCTF X CBCTF 2022九月挑战赛]ezflow

## 题目

- 来源：PCHAL-2026-4441（Easy）
- 题型：MISC

## 信号

MQTT主题ctf/misc发布信息,msg是hex→UTF8文本→逆转mojibake得483748字节base128

## 突破口

64个&0x7f值=base64解码得ZIP(flag.jpg加密),高位bit流藏密码pwd:

## 弯路 / 陷阱

取低7位base64解ZIP,高位bit解出密码@Dsy$r0aE.SR[42f*#s,steghide同密码提flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
