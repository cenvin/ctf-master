# 20261115 MISC · [Dest0g3 520迎新赛]EasyEncode

## 题目

- 来源：PCHAL-2026-4415（Easy）
- 题型：MISC

## 信号

zip真加密(CD/LOCAL flag_bits均0x0001)密码100861,encode.txt为3124字节Morse

## 突破口

crypto_chain.py morse --hex-chain解出unicode串,URL解码后base64得Dest0g3{Deoding_1s_e4sy_4_U}

## 弯路 / 陷阱

本题未要求包flag{},提交flag{Deoding_1s_e4sy_4_U}为False,须留Dest0g3{}前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
