# 20261115 CRYPTO · [INSHack2018]Crypt0r part 1

## 题目

- 来源：PCHAL-2026-1113（Easy）
- 题型：CRYPTO

## 信号

tar仅描述文件+AppleDouble,描述指向2018外链pcap仍可达,内有SEED:58与26字母置换表

## 突破口

pcap_analyze.py提密文,用给定表反查SELYO0E→CRYPT0R,JCTP→INSA解出personal key

## 弯路 / 陷阱

脚本给的JCTP{...}是密文非flag,subst频率分析失真,平台只认flag{内层内容}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
