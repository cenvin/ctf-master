# 20261123 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

控制流平坦化状态机ds:0x412280+CheckRemoteDebuggerPresent反调试

## 突破口

缺思路:需动调脱平坦化才能拿到serial

## 弯路 / 陷阱

wine缺kernel32.dll无法动态运行,objdump手推超限

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
