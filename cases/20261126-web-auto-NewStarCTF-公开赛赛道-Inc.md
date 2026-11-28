# 20261126 WEB · [NewStarCTF 公开赛赛道]IncludeOne

## 题目

- 来源：PCHAL-2026-2884（Easy）
- 题型：WEB

## 信号

include(seed.php)固定种子Hint=1219893521,php_mt_seed得种子1145146算第二次mt_rand=1202031004,POST guess通过(file=x得Baby Hacker)

## 突破口

需file含NewStar且不含base/..,flag.php%00NewStar与php://filter均include成功但无输出

## 弯路 / 陷阱

缺 PHP5.5环境验证flag.php变量输出,left<150收尾

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
