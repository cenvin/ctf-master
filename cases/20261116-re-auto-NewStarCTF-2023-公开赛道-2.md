# 20261116 RE · [NewStarCTF 2023 公开赛道]easy_RE

## 题目

- 来源：PCHAL-2026-4903（Easy）
- 题型：RE

## 信号

64位MinGW-w64 C++无壳带DWARF,提示Please input your flag/Right!/Wrong!,strings见后半e_to_rev3rse!!}

## 突破口

IDA打开即见两段明文,拼出flag{we1c0me_to_rev3rse!!},原题writeup佐证

## 弯路 / 陷阱

个别WP把we1c0me误写welc0me;前半是字符数组strings搜不到,须靠反汇编

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
