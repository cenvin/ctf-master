# 20261113 MISC · [CFI-CTF 2018]webLogon capture

## 题目

- 来源：PCHAL-2026-3932（Easy）
- 题型：MISC

## 信号

pcapng里POST /auth/login/的password是整串URL编码,响应Incorrect username or password

## 突破口

unquote得CFI{1ns3cur3_l0g0n};按题面CFI换成flag{}提交

## 弯路 / 陷阱

编码串前后有%20空格;pcap_analyze.py不支持pcapng(第五题已验证),直接strings看HTTP体最快

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
