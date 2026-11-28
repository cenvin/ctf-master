# 20261125 WEB · [NewStarCTF 公开赛赛道]IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

include固定种子mt_rand,hint=1219893521

## 突破口

php_mt_seed反推seed=1145146算出第2个mt_rand=1202031004

## 弯路 / 陷阱

POST guess单独通过但叠加file参数后校验不稳,差最后一步file读flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
