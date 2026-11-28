# 20261124 WEB · [CSCCTF 2019 Qual]FlaskLight

## 题目

- 来源：PCHAL-2026-1459（Easy）
- 题型：WEB

## 信号

search参数SSTI,{{7*7}}回显49

## 突破口

试lipsum.__globals__['os'].popen读flag返回空结果,命令回显为空疑似受限

## 弯路 / 陷阱

缺思路:剩时不足80秒需停手

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
