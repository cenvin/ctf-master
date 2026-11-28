# 20261126 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

靶机nc_ssl可达但无初始回显,32位ELF栈溢出偏移140

## 突破口

库提示DynELF可解析system,改用system(cat flag*)一次性回显避开shell超时截断

## 弯路 / 陷阱

run.py start只认access_url漏了access_urls[].url,手工从环境API取host:9999

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
