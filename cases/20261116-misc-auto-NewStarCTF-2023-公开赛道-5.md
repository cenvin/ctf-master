# 20261116 MISC · [NewStarCTF 2023 公开赛道]永不消逝的电波

## 题目

- 来源：PCHAL-2026-4517（Easy）
- 题型：MISC

## 信号

wav有节奏beep,能量ON仅0.1/0.3s、OFF仅0.1/0.5s两档,标准摩斯

## 突破口

按ON时长分点划、OFF长间隔断字母,解码FLAGTHEBESTCTFERISYOU,小写包flag{}

## 弯路 / 陷阱

crypto_chain.py morse可复用验证;FLAG是提示前缀,真答案取其后内容

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
