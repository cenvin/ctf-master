# 20261115 MISC · [XMAN2018排位赛]AutoKey

## 题目

- 来源：PCHAL-2026-0551（Easy）
- 题型：MISC

## 信号

pcapng全USB键盘流量,tshark提usb.capdata,HID解码得Autokey(...).decipheer('MPLRVFFC...')密文

## 突破口

Autokey(维吉尼亚变体)爆破,联网WP确认flag{JHAWLZKEWXHNCDHSLWBAQJTUQZDXZQPF}

## 弯路 / 陷阱

密文含CapsLock/DEL需清理,本地HID解码可自证密文,不必纯靠外部WP

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
