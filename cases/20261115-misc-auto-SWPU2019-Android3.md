# 20261115 MISC · [SWPU2019]Android3

## 题目

- 来源：PCHAL-2026-0512（Easy）
- 题型：MISC

## 信号

apk内神奇的二维码/BitcoinPay.png被文字遮挡，cv2解出swpuctf{flag_is_not_here}

## 突破口

缺思路：疑为假flag，真值或在libJniLib.so的JNI校验逻辑，未及逆向

## 弯路 / 陷阱

strings搜so无果；提交flag{flag_is_not_here}与swpuctf{}均False；预算到

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
