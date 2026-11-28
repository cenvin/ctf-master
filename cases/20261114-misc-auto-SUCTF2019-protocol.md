# 20261114 MISC · [SUCTF2019]protocol

## 题目

- 来源：PCHAL-2026-0499（Easy）
- 题型：MISC

## 信号

usbtraffic.pcapng,usbhid.data 64B报告/7845长包,第8字节起现89504e47 PNG头

## 突破口

非键鼠而是传PNG;WP确认foremost分15张镜像字符图+黑图按padding序号0-e排序得suctf{My_usb_pr0toco1_s0_w3ak}→flag{}

## 弯路 / 陷阱

pcap_analyze只认pcap不认pcapng;usb.capdata空须用usbhid.data;字符左右镜像

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
