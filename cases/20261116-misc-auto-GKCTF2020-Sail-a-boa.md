# 20261116 MISC · [GKCTF2020]Sail a boat down the river

## 题目

- 来源：PCHAL-2026-4328（Easy）
- 题型：MISC

## 信号

mp4+加密rar,15s处二维码→百度网盘链接,提取码藏在刷卡器闪光

## 突破口

摩斯yw8g→网盘数独密钥52693795149137→AES得rar密码GG0kc.tf→ovex是zlib压缩XML拼Lyric歌词得flag

## 弯路 / 陷阱

rar文件名加密须-p试;ovex非zip;歌词节点XML顺序乱,且writeup链路不可凭空猜

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
