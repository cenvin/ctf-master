# 20261116 MISC · [BSidesSF2019]thekey

## 题目

- 来源：PCHAL-2026-0566（Easy）
- 题型：MISC

## 信号

pcapng实为USB键盘流量，脚本报非标准pcap不支持

## 突破口

tshark提capdata按release全0包去重，模拟vim命令得MY_FAVOURITE_EDITOR_IS_VIM

## 弯路 / 陷阱

按键直拼漏了vbU/vi{U转大写与au改favourite，首次提交小写被拒

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
