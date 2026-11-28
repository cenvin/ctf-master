# 20261117 RE · [NewStarCTF 2023 公开赛道]AndroGenshin

## 题目

- 来源：PCHAL-2026-4916（Easy）
- 题型：RE

## 信号

APK双类it_is_not_RC4/base64,用户名genshinimpact

## 突破口

RC4(v0_3,int[]密文)生成自定义base64表再用表反解

## 弯路 / 陷阱

flag藏密码框,读库无同类从头逆

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
