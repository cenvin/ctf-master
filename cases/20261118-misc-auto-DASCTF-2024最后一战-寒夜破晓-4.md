# 20261118 MISC · [DASCTF 2024最后一战｜寒夜破晓，冬至终章]手把天尊

## 题目

- 来源：PCHAL-2026-4601（Easy）
- 题型：MISC

## 信号

USB手柄48B报告,byte9四态01210循环=21次招式按压

## 突破口

官方WP:trigger分段+左摇杆偏移累加画轨迹,21段读出you_are_shouba_master

## 弯路 / 陷阱

陷阱:路由脚本不支持pcapng,draw首版trigger/摇杆索引错位致空白,按WP用line16:20判trigger,line20:28解摇杆

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
