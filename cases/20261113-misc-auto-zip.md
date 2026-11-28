# 20261113 MISC · zip

## 题目

- 来源：PCHAL-2026-0448（Easy）
- 题型：MISC

## 信号

68个132B真加密zip,每个data.txt仅4字节

## 突破口

CRC32碰撞出内容拼base64=RAR,注释藏flag

## 弯路 / 陷阱

纯CRC爆破太慢,靠writeup拿到最终flag{nev3r_enc0de_t00_sm4ll_fil3_w1th_zip}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
