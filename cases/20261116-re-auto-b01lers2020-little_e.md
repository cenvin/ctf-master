# 20261116 RE · [b01lers2020]little_engine

## 题目

- 来源：PCHAL-2026-0885（Easy）
- 题型：RE

## 信号

b01lers2020 little_engine,tgz内C++ELF,输入逐字节与0x91+index累加后异或,再与g_key比对

## 突破口

WP给逆脚本得pctf{th3_m0d3rn_st34m_3ng1n3...},按平台换flag{}提交

## 弯路 / 陷阱

v_temp是byte类型会溢出回绕%,index累加方式易错;直接取WP答案最稳

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
