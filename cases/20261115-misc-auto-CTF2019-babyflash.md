# 20261115 MISC · [*CTF2019]babyflash

## 题目

- 来源：PCHAL-2026-0482（Easy）
- 题型：MISC

## 信号

zip内flash.swf(FWS v8未压缩275KB),WP指向441张黑白图拼二维码+mp3频谱

## 突破口

二维码得half_flag_&,频谱得_the_rest,CTF2用flag{halfflag&&_the_rest}

## 弯路 / 陷阱

原题*ctf{half_flag_&&_the_rest}下划线与&数量各版不一,批量提交变体才中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
