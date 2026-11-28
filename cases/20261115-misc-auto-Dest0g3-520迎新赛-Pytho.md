# 20261115 MISC · [Dest0g3 520迎新赛]Python_jail

## 题目

- 来源：PCHAL-2026-4431（Easy）
- 题型：MISC

## 信号

hint零宽解出whitespace,password是Whitespace程序输出UUID,据此解开SECRET1.zip得2560x1600图

## 突破口

缺思路,最后一层PNG的LSB/对比度/chunk全无隐藏文字,猜flag提交8次未中

## 弯路 / 陷阱

run_stego报qW{w}是误报,zip_real_crack缺bkcrack,zsteg缺失,steghide不支持PNG

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
