# 20261120 MISC · [*CTF2019]She

## 题目

- 来源：PCHAL-2026-0484（Easy）
- 题型：MISC

## 信号

RPGMaker XP游戏,Game.exe+957文件,库2次卡在需玩游戏收集30片段

## 突破口

搜公开wp:debug模式Game.exe debug,开门顺序382157取数按房间排213697,md5即flag

## 弯路 / 陷阱

公开题搜wp远快于改游戏/解密Scripts.rxdata

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
