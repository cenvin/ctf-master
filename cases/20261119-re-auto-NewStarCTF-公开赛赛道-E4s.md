# 20261119 RE · [NewStarCTF 公开赛赛道]E4sy_Mix (hard)

## 题目

- 来源：PCHAL-2026-4876（Easy）
- 题型：RE

## 信号

PE32有.scode段(SMC自修改),主函数在40121d对.scode每字节xor0x54解密

## 突破口

解密scode是RC4:key=flag{This_a_fake_flag}@404018,PRGA在401110,目标33字节@4030fc

## 弯路 / 陷阱

Python标准RC4解target得flag,库无命中从头逆

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
