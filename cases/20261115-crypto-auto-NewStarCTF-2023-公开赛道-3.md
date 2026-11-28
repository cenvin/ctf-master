# 20261115 CRYPTO · [NewStarCTF 2023 公开赛道]Rotate Xor

## 题目

- 来源：PCHAL-2026-3813（Easy）
- 题型：CRYPTO

## 信号

rx.py:k1经12轮rotl(key,3)^k2得enc_k1;ct=xor(flag,long_to_bytes(k1))循环异或;给了enc_k1/k2/ct

## 突破口

逆运算key=rotr(key^k2,3)逆推12轮得k1=16951294042421121421;8字节key循环异或ct

## 弯路 / 陷阱

pwn.xor是循环异或非等长,路由表等长xor不适用;long_to_bytes按bit_length定长

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
