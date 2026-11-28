# 20261116 RE · [NewStarCTF 2023 公开赛道]lazy_activtiy

## 题目

- 来源：PCHAL-2026-4902（Easy）
- 题型：RE

## 信号

apk题名lazy_activtiy描述嘘别说话,FlagActivity要点按钮10000次才显示

## 突破口

WP揭示flag直接藏在layout_2布局的editTextTextPersonName2里:flag{Act1v1ty_!s_so00oo0o_Impor#an#}

## 弯路 / 陷阱

resources.arsc与dex的strings都搜不到(在二进制XML布局),不必真去点一万次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
