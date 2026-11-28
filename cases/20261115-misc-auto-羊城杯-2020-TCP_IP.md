# 20261115 MISC · [羊城杯 2020]TCP_IP

## 题目

- 来源：PCHAL-2026-3991（Easy）
- 题型：MISC

## 信号

68个TCP包源IP各异,pcap_analyze.py只看载荷未命中;ip.id低字节拼出@iH<,{*;oUp...

## 突破口

IP头Identification隐写,低字节转ASCII得base91串解码出wMt84iS06mCbbfuOfuVXCZ8MSsAFN1GA

## 弯路 / 陷阱

base91串后半有@iH<重复干扰段需逐字符解码,别追TCP流载荷

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
