# 20261121 RE · brichfire

## 题目

- 来源：PCHAL-2026-0015（Easy）
- 题型：RE

## 信号

32位PE CrackMe,serial≤10字符校验+反调试CheckRemoteDebuggerPresent

## 突破口

wine运行无输出,字符串定位偏移算错未找到比较逻辑

## 弯路 / 陷阱

缺IDA级静态逆向时间,8分钟内未还原算法

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
