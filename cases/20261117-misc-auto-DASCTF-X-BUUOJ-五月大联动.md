# 20261117 MISC · [DASCTF X BUUOJ 五月大联动]sseddoG

## 题目

- 来源：PCHAL-2026-4346（Easy）
- 题型：MISC

## 信号

pcap里HTTP传Top_secret.zip+Athena.png

## 突破口

私钥RSA解密data得前半,sign用公钥e次幂得后半803ed43b740025b6,拼接

## 弯路 / 陷阱

两把私钥相同,flag被拆两段,补花括号单独提交都错

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
