# 20261128 WEB · [NewStarCTF]So Baby RCE Again

## 题目

- 来源：PCHAL-2026-5142（Easy）
- 题型：WEB

## 信号

cmd 参数 shell_exec 执行但无回显；过滤仅 bash|curl

## 突破口

重定向 ls 到 Web 目录列目录，发现 /ffll444aaggg，再重定向 cat 到 out2.txt 读取

## 弯路 / 陷阱

无回显 RCE 的第一选择是写 Web 目录再 HTTP 取回

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

shell_exec 不回显时不要反复试命令，先解决「输出去哪」：重定向到 Web 可访问目录，用 HTTP 把结果取回。列目录发现奇怪文件名后直接 cat，无需猜路径。
