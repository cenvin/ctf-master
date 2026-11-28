# 20261122 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

PE32 CrackMe有反调试IsDebuggerPresent/CheckRemoteDebuggerPresent

## 突破口

编码数据表+WinCrypt AES，wine缺kernel32无法动态跑

## 弯路 / 陷阱

缺IDA/wine完整环境，WP的DASCTF Apr flag格式不符，6次提交均错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
