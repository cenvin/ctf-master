# 20261113 MISC · [SUCTF2018]followme

## 题目

- 来源：PCHAL-2026-0546（Easy）
- 题型：MISC

## 信号

pcapng为HTTP登录流量

## 突破口

strings直接grep出POST参数password=SUCTF{password_is_not_weak}

## 弯路 / 陷阱

脚本pcap_analyze只支持pcap不支持pcapng,别死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
