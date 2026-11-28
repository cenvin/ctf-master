# 20261114 PWN · warmup

## 题目

- 来源：PCHAL-2026-0064（Easy）
- 题型：PWN

## 信号

32位静态stripped ELF,warmup PWN;start返回ERR 409 agent_environment_limit,同时仅1个靶机被第8题占用

## 突破口

缺环境且缺思路:静态无符号须逆向找main与溢出偏移

## 弯路 / 陷阱

按铁律ERR不重试直接skip;后续靶机题须先DELETE释放旧环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
