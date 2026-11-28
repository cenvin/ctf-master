# 20261122 RE · [GKCTF2020]WannaReverse

## 题目

- 来源：PCHAL-2026-4799（Easy）
- 题型：RE

## 信号

勒索软件:flag.txt.Encry=WannaReverse头+base64 RSA密文

## 突破口

clickme.exe内嵌完整RSA PRIVATE KEY,解密得数字串30776159143604297789676442413079

## 弯路 / 陷阱

该数字串非ASCII/hex可直接读,2种flag格式提交均失败,缺最终flag编码线索

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
